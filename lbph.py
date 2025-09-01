'''
Program to compute LBP and its histogram (LBPH)
...
Author: SWAPPY404 <challaniswapnil98@gmail.com>
Date: 1-OCT-2024

BSD 3-Clause License

Copyright (c) 2024, SWAPPY404

Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:

1. Redistributions of source code must retain the above copyright notice, this
   list of conditions and the following disclaimer.

2. Redistributions in binary form must reproduce the above copyright notice,
   this list of conditions and the following disclaimer in the documentation
   and/or other materials provided with the distribution.

3. Neither the name of the copyright holder nor the names of its
   contributors may be used to endorse or promote products derived from
   this software without specific prior written permission.

THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS "AS IS"
AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE
IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT HOLDER OR CONTRIBUTORS BE LIABLE
FOR ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL
DAMAGES (INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR
SERVICES; LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER
CAUSED AND ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY,
OR TORT (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.

'''
import numpy as np

def get_lbph(img, gx, gy, bins):

    lbp = []
    lbp_hist = []
    
    if(len(img.shape) == 3):
        return lbp, lbp_hist

    in_h, in_w = img.shape
    lbp_w = (in_w-3)+1
    lbp_h = (in_h-3)+1

    lbp = np.zeros((lbp_h, lbp_w), dtype = np.uint8)
    
    for y in range(lbp_h):
        for x in range(lbp_w):
            out_pix = 0
            
            mid_pix = img[y+1, x+1]

            if(mid_pix > img[y+0, x+0]):
                out_pix |= (1 << 0)
            if(mid_pix > img[y+0, x+1]):
                out_pix |= (1 << 1)
            if(mid_pix > img[y+0, x+2]):
                out_pix |= (1 << 2)
            if(mid_pix > img[y+1, x+2]):
                out_pix |= (1 << 3)
            if(mid_pix > img[y+2, x+2]):
                out_pix |= (1 << 4)
            if(mid_pix > img[y+2, x+1]):
                out_pix |= (1 << 5)
            if(mid_pix > img[y+2, x+0]):
                out_pix |= (1 << 6)
            if(mid_pix > img[y+1, x+0]):
                out_pix |= (1 << 7)
            
            lbp[y, x] = out_pix

    lbp_hist = np.zeros((gx*gy*bins), dtype = np.uint32)
    
    for y in range(gy):
        for x in range(gx):
            for yy in range((lbp_h//gy)):
                for xx in range((lbp_w//gx)):
                    loc = ((x+(y*gx))*bins)+((((lbp[(yy+(y*(lbp_h//gy))), (xx+(x*(lbp_w//gx)))])/255)*bins))
                    loc = int(loc)
                    if(loc >= (gx*gy*bins)):
                        loc = (gx*gy*bins)-1
                        
                    if(lbp_hist[loc] < 255):
                        lbp_hist[loc] += 1

    lbp_hist = np.array(lbp_hist, dtype = float)
    lbp_hist /= np.max(lbp_hist)

    return(lbp, lbp_hist)
