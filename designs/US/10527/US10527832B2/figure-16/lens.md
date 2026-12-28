# Projection optics for extreme ultraviolet lithography, 10 freeform mirrors, 4x in x and 8x in y, NA 0.55

- lens: US10527832B2/figure-16
- source: US10527832B2
- example: FIG. 16, tables 1 to 6
- type: lithography, mirrors
- elements: 10
- surfaces: biconic with XY polynomial, mirror, tilted and decentered
- materials: mirrors
- configurations: 1
- object: finite
- numerical_aperture: 0.55
- wavelength_um: 0.0135
- reading: AI

## Description

Ten freeform mirrors that image a mask onto a wafer with extreme ultraviolet light. By Carl Zeiss
SMT, from the patent "Imaging optical unit and projection exposure apparatus including same". The
picture is four times smaller in x and eight times smaller in y. The mirrors are biconic surfaces
with an XY polynomial up to order 16, symmetric in x, with up to 77 coefficients each. The light
grazes 7 of the mirrors and meets the other 3 nearly head-on.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- The table goes from the wafer to the mask, against the light, as in the patent.
- Thickness is the distance to the next surface along z.
- Each surface has a place of its own: the patent prints its y and z, its tilt about x and, for
  some, a turn of 180 deg about y or z. Each is shifted and turned, and then the axes go back. The
  thickness is the difference of two printed z values, so its sign does not tell the direction of
  the light.
- Surface: z = (x²/Rx + y²/Ry) / (1 + sqrt(1 - (1+Kx) (x/Rx)² - (1+Ky) (y/Ry)²)) + the sum of the
  coefficients times x^i y^j. Kx and Ky are 0 for all mirrors, which is the one line K in the table.
  The radius cell gives Ry and Rx. The patent numbers the coefficients order by order: C7 is x^2
  y^1, C9 x^0 y^3, C10 x^4 y^0, C12 x^2 y^2 and so on.
- A coordinate break moves and turns the axes for everything after it: first by the decenters, then
  about x, then about the new y, then about the new z ("tilts first": the reverse). A positive tilt
  about x turns the z axis towards -y. Its thickness follows the new z axis.

## System

- Object at a distance of 598.57071024 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.55.
- Fields, object height in mm as (x, y): (0, 0), (13, -1.043), (0, 0.6), (0, -0.6). The field of the
  wafer is 26 mm wide in x and 1.2 mm in y. It is an arc: its middle line is y = -0.0061725 x².
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: surface 5. It is the plane "AS" of table 4. Its edge is a polygon, printed in table 6 of the
  patent.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -657.0202697, x: -734.4004894 | 0 | mirror | mirror 10 |
| 3 | coordinate break |  | -376.48898351 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | sphere | infinity | 0 | air | stop |
| 6 | coordinate break |  | -54.65403608 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 460.9714044, x: -12562.3978818 | 0 | mirror | mirror 9 |
| 9 | coordinate break |  | 816.65462323 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 5791.7291983, x: -575.3229751 | 0 | mirror | mirror 8 |
| 12 | coordinate break |  | 189.98549182 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -3174.1309526, x: -606.8691199 | 0 | mirror | mirror 7 |
| 15 | coordinate break |  | 143.52455394 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | biconic with XY polynomial | y: -11822.7733555, x: -1436.3061494 | 0 | mirror | mirror 6 |
| 18 | coordinate break |  | 164.09063370 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | biconic with XY polynomial | y: -1971.1259111, x: -9362.1535679 | 0 | mirror | mirror 5 |
| 21 | coordinate break |  | 63.55545661 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | biconic with XY polynomial | y: -3555.8466750, x: 6861.0562164 | 0 | mirror | mirror 4 |
| 24 | coordinate break |  | -218.26314964 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | biconic with XY polynomial | y: -4556.7426213, x: 2563.4374143 | 0 | mirror | mirror 3 |
| 27 | coordinate break |  | -292.12515659 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | biconic with XY polynomial | y: 1778.2511025, x: 2144.5772392 | 0 | mirror | mirror 2 |
| 30 | coordinate break |  | -704.17641349 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | biconic with XY polynomial | y: -1234.0328093, x: -2250.8223229 | 0 | mirror | mirror 1 |
| 33 | coordinate break |  | 1627.17852670 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 8 | surface 11 | surface 14 | surface 17 | surface 20 | surface 23 | surface 26 | surface 29 | surface 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^1 | 3.69063959e-08 | -1.2415416e-06 | 8.08885419e-07 | 1.99960334e-07 | 1.57128053e-07 | -6.04832777e-08 | 1.47174165e-07 | -1.54543937e-08 | -2.02349511e-07 | -4.47155696e-08 |
| x^0 y^3 | 2.66875657e-08 | 4.96623107e-07 | 6.65643923e-07 | 4.27141747e-07 | -3.34981946e-09 | -8.66725882e-08 | 9.71264337e-08 | -1.3262412e-07 | -6.85116155e-07 | -8.34709137e-08 |
| x^4 y^0 | 2.9547202e-11 | 7.16764893e-10 | 3.26524288e-10 | -4.96508598e-11 | -5.60920252e-10 | -5.19419734e-10 | -4.29421164e-10 | 2.59981694e-10 | 1.08486268e-10 | -9.51355472e-12 |
| x^2 y^2 | -1.23835916e-10 | 2.80108561e-10 | 5.2511967e-11 | -3.38689422e-10 | 9.43006288e-11 | 2.92728662e-10 | -3.22000121e-12 | 1.26264564e-10 | 2.19370571e-10 | 1.84572916e-11 |
| x^0 y^4 | -4.04124392e-11 | 8.30415899e-10 | 3.45807814e-09 | -1.80994732e-09 | -3.39581207e-10 | 9.5562028e-11 | 1.61657252e-11 | -3.08175659e-10 | 2.39600029e-09 | 6.91893219e-11 |
| x^4 y^1 | -4.94171988e-14 | 5.31867408e-13 | 1.86022203e-12 | 8.88853426e-13 | -8.74520619e-13 | -4.55344074e-13 | -9.11518252e-14 | -6.19660886e-13 | -1.93335656e-13 | -1.01331703e-14 |
| x^2 y^3 | 1.00169592e-13 | -1.86998622e-13 | 5.65074321e-12 | 5.45383685e-13 | 8.9652743e-13 | -5.63011302e-13 | -1.97539527e-13 | 3.79403726e-13 | 3.50480797e-13 | -5.03659529e-14 |
| x^0 y^5 | 6.59876526e-14 | 1.75493769e-11 | 2.90258207e-11 | 1.01953855e-11 | 2.52232581e-13 | 1.68302363e-13 | -3.10246067e-14 | -6.91098785e-13 | -8.84706639e-12 | 6.81027324e-13 |
| x^6 y^0 | -2.64924221e-17 | 7.39160615e-16 | 5.30674539e-16 | 2.2753959e-16 | 6.47555202e-16 | -6.64814497e-16 | -7.73697664e-16 | 1.20632123e-18 | 1.59763018e-16 | -4.12139115e-18 |
| x^4 y^2 | -2.87951218e-16 | 4.52997751e-15 | 2.2356219e-15 | -7.13626682e-16 | -1.32836218e-16 | -9.16606761e-16 | 2.62452743e-16 | 5.37789494e-16 | 2.23737227e-16 | -5.96632077e-19 |
| x^2 y^4 | -4.07410513e-16 | -2.93129363e-14 | 3.3142465e-14 | -1.87578681e-14 | 1.18754896e-15 | 2.23227763e-15 | -7.65808804e-18 | 8.58775544e-16 | -1.91043224e-15 | -1.67854518e-16 |
| x^0 y^6 | -9.34250924e-17 | 3.65825069e-14 | 2.51601087e-13 | -4.34450496e-14 | -1.10389387e-14 | 2.23964772e-15 | 1.0729483e-16 | -2.17568078e-15 | 3.41011771e-14 | -3.26198923e-15 |
| x^6 y^1 | -1.22857674e-19 | -1.03235642e-17 | 9.32984402e-18 | 5.19911313e-18 | 7.75824639e-19 | -5.59817103e-19 | 1.29228359e-19 | -5.15438214e-19 | -1.5173488e-18 | -1.23539866e-20 |
| x^4 y^3 | 9.80843812e-20 | 2.34402809e-17 | 5.36488954e-17 | 1.2379654e-17 | -1.94031366e-17 | -5.93474728e-18 | -1.56954396e-18 | -2.20721288e-18 | -1.81450703e-18 | -1.01642369e-19 |
| x^2 y^5 | 3.62733816e-19 | -7.87362284e-17 | 4.59915021e-16 | -6.38224202e-17 | 4.26085874e-17 | -1.41084199e-17 | -1.88777908e-19 | 2.70328561e-18 | 1.34327987e-17 | 2.08707523e-18 |
| x^0 y^7 | 1.66523364e-19 | 1.74531656e-16 | 2.18402354e-15 | 7.32954226e-16 | 5.92235543e-17 | -1.2803738e-17 | 1.09375115e-18 | -5.82231391e-18 | -1.35927823e-16 | 1.35676632e-17 |
| x^8 y^0 | -2.16918403e-22 | 2.33698767e-22 | 6.89496337e-21 | -1.69523033e-21 | -2.63128096e-21 | 1.48907853e-20 | 1.81284194e-20 | 3.29151135e-21 | -1.18313413e-21 | 5.2487886e-24 |
| x^6 y^2 | -7.61751871e-22 | -5.69813915e-20 | -9.46720654e-21 | -2.35620799e-20 | 5.31525209e-20 | 4.9858925e-21 | -1.31941357e-21 | 9.99987503e-22 | 1.21847818e-20 | -2.59100948e-23 |
| x^4 y^4 | -1.64583614e-21 | 5.46056869e-20 | 4.20382245e-19 | 1.73539713e-19 | -5.4304615e-20 | 1.61264378e-20 | 1.74075218e-21 | -1.20404474e-21 | 1.52570279e-20 | 1.50895827e-21 |
| x^2 y^6 | -1.13822065e-21 | -3.30030364e-19 | 4.64308428e-18 | -9.99259336e-19 | -1.5835119e-19 | 5.95552526e-20 | 5.21546896e-22 | 8.70959764e-21 | -1.07126011e-19 | -2.04328939e-21 |
| x^0 y^8 | -2.34451904e-22 | 2.33237083e-18 | 1.85298325e-17 | -7.42793604e-18 | -2.40981179e-19 | 4.03029095e-20 | -5.35455563e-21 | -1.7557778e-20 | 5.55501799e-19 | -8.18228919e-21 |
| x^8 y^1 | 8.75776859e-26 | 5.70493913e-23 | -7.61314101e-23 | -4.78484276e-24 | -9.252226e-23 | 1.9680316e-23 | -1.62256468e-23 | -3.84578437e-24 | 3.0366606e-24 | 1.9037731e-26 |
| x^6 y^3 | -4.00067035e-26 | -1.46948197e-22 | 5.19316088e-22 | 1.05986029e-22 | 1.97027352e-22 | -1.00547236e-23 | -5.6305645e-24 | 4.55124425e-24 | -4.8303596e-23 | 1.81860592e-24 |
| x^4 y^5 | 1.09288997e-24 | 1.03336009e-22 | 3.88873449e-21 | 6.79849158e-21 | 3.51758796e-22 | -1.91267262e-22 | -3.24732012e-23 | -7.24135312e-24 | -8.75469222e-23 | 3.86233996e-24 |
| x^2 y^7 | 1.1330853e-24 | -1.09551134e-20 | 3.16378948e-20 | -1.58604135e-22 | -1.34212548e-21 | -2.39856755e-22 | -3.1476626e-23 | 3.61120405e-23 | 6.66706205e-22 | 2.94340802e-23 |
| x^0 y^9 | 3.03020173e-25 | 1.25291997e-21 | 1.29630949e-19 | -2.88945615e-19 | -7.34510578e-21 | -4.65208006e-24 | -8.25712315e-23 | -4.58224601e-23 | -2.83924503e-21 | -2.45607103e-22 |
| x^10 y^0 | -3.58358372e-29 | 7.31506816e-26 | -3.09744226e-26 | 3.56030953e-26 | 5.34769718e-26 | -1.24196789e-25 | -1.22035422e-25 | -3.61523663e-26 | 1.53678664e-26 | -6.02718749e-29 |
| x^8 y^2 | -2.21538575e-27 | 7.81233903e-25 | 7.350488e-25 | 1.44299981e-25 | -1.46733898e-25 | -1.39131389e-26 | 2.1979079e-26 | 1.43276371e-26 | -1.45270248e-26 | -1.58630158e-28 |
| x^6 y^4 | -4.70796873e-27 | 4.91236495e-25 | 6.62741382e-24 | -1.25039871e-24 | 8.94977481e-25 | 1.87925685e-25 | -2.21460597e-25 | 3.97624231e-26 | 1.93243765e-25 | -1.13966571e-26 |
| x^4 y^6 | -5.96335162e-27 | 2.4312637e-23 | 2.49868147e-23 | 3.79170632e-23 | 8.34824517e-24 | -4.61534248e-26 | 1.40360697e-25 | 3.93632804e-26 | 6.56765218e-25 | -3.93947663e-26 |
| x^2 y^8 | -3.50703353e-27 | -1.43128106e-23 | 2.87275346e-22 | -2.28394342e-22 | 3.96940469e-23 | -7.19198667e-25 | 6.63180659e-26 | 1.60710475e-25 | -1.42738574e-24 | 3.90241817e-26 |
| x^0 y^10 | -6.99450709e-28 | -1.80452447e-23 | 6.5185382e-22 | 7.9281819e-21 | 1.71260448e-23 | -9.4740782e-25 | 1.16293011e-24 | -1.5094228e-25 | 1.86196799e-23 | 1.32487977e-24 |
| x^10 y^1 | -1.61117994e-30 | -1.84677697e-28 | 2.64402679e-27 | -1.3085233e-28 | 1.25830166e-28 | -3.89993279e-28 | 2.39452189e-28 | -5.95221041e-29 | 4.99747994e-30 | 1.93153235e-32 |
| x^8 y^3 | -1.16473081e-30 | 2.19286675e-27 | -7.15898772e-27 | -2.38761271e-27 | -1.17222643e-26 | -7.7510764e-28 | 2.11360977e-28 | 4.63199416e-29 | 3.8415391e-28 | -1.324697e-29 |
| x^6 y^5 | -2.37008454e-31 | -3.33316033e-26 | 5.03624411e-26 | -1.72496753e-25 | -8.06944964e-26 | 1.58629087e-28 | 1.53493255e-27 | 2.12042836e-28 | -6.9991556e-28 | -6.67848073e-29 |
| x^4 y^7 | 3.00335849e-30 | 3.92884481e-26 | 9.04008197e-25 | -9.96853074e-25 | -1.777645e-25 | 2.67086221e-27 | 1.73258825e-27 | -8.82768575e-29 | -6.92676904e-27 | -2.28671694e-28 |
| x^2 y^9 | 3.19629075e-30 | 2.1801091e-25 | 6.23218519e-24 | 4.0486111e-24 | 3.51749177e-25 | 3.02506968e-27 | 1.89943748e-27 | 2.05658318e-28 | -1.20583672e-26 | -1.06954529e-27 |
| x^0 y^11 | 7.65128241e-31 | 3.76183171e-25 | 2.7940315e-24 | 1.05436189e-22 | 8.60396189e-25 | -1.05267475e-27 | -6.78409159e-27 | -7.68900425e-28 | -1.03657365e-25 | 4.01723503e-27 |
| x^12 y^0 | -1.91587489e-33 | -6.53917767e-31 | -5.1401291e-31 | -3.33000529e-31 | 3.39100031e-31 | 6.99474964e-31 | -8.31622879e-31 | 4.38762936e-31 | -1.50485978e-31 | 3.44314733e-34 |
| x^10 y^2 | -6.3352757e-33 | -7.70691096e-30 | -1.30087901e-29 | -9.05678997e-31 | 1.36090632e-29 | -1.11788544e-30 | -4.12396608e-31 | 1.09189223e-31 | -6.7274722e-31 | 4.61934621e-33 |
| x^8 y^4 | -2.68605738e-32 | 2.72123325e-29 | 2.86409772e-29 | -1.68879173e-29 | 2.20044136e-28 | -5.43878014e-30 | 5.98730083e-30 | -1.2942667e-30 | -2.09103814e-30 | 9.7553163e-32 |
| x^6 y^6 | -4.03473776e-32 | -5.09790538e-29 | 1.12849703e-27 | -2.18032628e-27 | 1.03960723e-27 | 1.23660546e-29 | -3.91382918e-30 | -1.73477097e-30 | 4.71768609e-30 | 7.08087843e-31 |
| x^4 y^8 | -2.81045215e-32 | -6.57928887e-28 | 2.04737375e-26 | -4.36181405e-28 | -2.39900221e-28 | 5.48029981e-29 | -1.96586366e-29 | -2.08448538e-30 | 4.63042169e-29 | 3.48735757e-30 |
| x^2 y^10 | -8.65461633e-33 | -7.35194127e-28 | 8.31543064e-26 | -6.73559091e-26 | -7.22531169e-27 | 1.09865111e-28 | -1.26298975e-29 | 5.40127174e-31 | 1.00368421e-28 | 3.05193351e-30 |
| x^0 y^12 | -1.49793169e-33 | 1.85196124e-27 | 1.58129737e-26 | -3.69111464e-24 | -9.40283051e-27 | 5.64640637e-29 | 2.15725037e-29 | -2.97171076e-30 | 3.73712248e-28 | -3.77785192e-29 |
| x^12 y^1 | 4.53012982e-36 | -1.02285876e-33 | -4.93314114e-32 | 2.85489276e-33 | -4.0464514e-33 | 4.14302887e-33 | -7.71587297e-34 | 8.3168184e-34 | -1.65391189e-34 | -3.87662297e-37 |
| x^10 y^3 | 2.54612905e-36 | -3.6722778e-32 | 1.14717524e-31 | 1.88972554e-32 | -1.29123817e-31 | 8.05699222e-33 | -8.18026324e-34 | 6.44354839e-35 | -3.71718537e-33 | 4.38344066e-35 |
| x^8 y^5 | 1.70326511e-35 | 9.50345059e-32 | 2.57037531e-30 | 1.50455069e-30 | -1.69956303e-30 | -1.38058454e-32 | -2.23668044e-32 | -3.05694518e-33 | -1.10594865e-32 | 4.33488416e-34 |
| x^6 y^7 | 2.30381702e-35 | 1.08039148e-30 | 1.52877695e-29 | 2.25705081e-29 | -3.60111295e-30 | -1.61814701e-31 | -3.93915728e-32 | -1.65211987e-33 | -2.96793072e-32 | 1.30804231e-33 |
| x^4 y^9 | 1.27582326e-35 | -9.29374103e-32 | 1.79359716e-28 | 1.49931011e-28 | 8.18553152e-30 | -5.63634809e-31 | 5.00804831e-32 | -2.54387617e-33 | -1.51653474e-31 | 4.57893447e-33 |
| x^2 y^11 | -1.61856789e-36 | -8.25859184e-30 | 5.11599223e-28 | -3.16012215e-27 | 4.04642225e-29 | -7.51287066e-31 | 2.64483916e-32 | 8.14112074e-33 | -2.90810312e-31 | 2.45658352e-32 |
| x^0 y^13 | -7.47484269e-37 | -1.66224976e-30 | 7.80016027e-29 | 9.51596316e-27 | 3.61186108e-29 | -2.69646399e-31 | -3.59102851e-32 | -6.83029173e-33 | -7.51639723e-31 | -3.68415437e-34 |
| x^14 y^0 | 1.74529262e-39 | 3.09714859e-36 | 2.53274907e-35 | -1.29510753e-36 | -3.9496471e-36 | 6.76545884e-37 | 1.5481755e-35 | -3.17144487e-36 | 8.04711407e-37 | -9.00084302e-40 |
| x^12 y^2 | 5.88732768e-39 | 4.80419849e-35 | 3.82070681e-34 | -9.63058299e-37 | 5.41859042e-36 | 1.71209639e-35 | 3.7039998e-36 | -4.20690395e-36 | 8.17820926e-36 | -2.62614251e-38 |
| x^10 y^4 | 5.70551644e-38 | -2.17962248e-35 | -5.26183475e-34 | -9.48011591e-35 | 5.41090443e-34 | 8.84555232e-35 | -5.90401086e-35 | 8.72773964e-36 | 3.28218214e-35 | -3.8585807e-37 |
| x^8 y^6 | 9.34482358e-38 | -1.11472973e-33 | 1.87948261e-32 | 3.58236003e-32 | 3.85862042e-33 | 1.48083159e-34 | 9.78370689e-35 | 2.19860783e-35 | 5.9280819e-35 | -3.27892795e-36 |
| x^6 y^8 | 4.17320032e-38 | -4.45403337e-34 | 5.17877418e-32 | -2.64292004e-32 | 2.33823444e-33 | 6.79453681e-34 | 2.25712946e-34 | 2.25057433e-35 | 6.28444259e-35 | -1.32806263e-35 |
| x^4 y^10 | -4.20494195e-38 | 7.28326516e-33 | 5.42189824e-31 | 2.88402028e-30 | -2.47168085e-32 | 1.29842501e-33 | -1.78901202e-35 | 1.48798494e-35 | 1.91142178e-34 | -7.94200305e-35 |
| x^2 y^12 | -4.24589053e-38 | -1.29581947e-32 | 1.18221722e-30 | 3.81171481e-29 | -7.40994837e-32 | 1.39664061e-33 | -1.50146406e-35 | 1.98990075e-35 | 3.09789778e-34 | -8.71651492e-35 |
| x^0 y^14 | -4.39618163e-39 | -1.46429864e-32 | 1.65226721e-31 | 2.0730927e-28 | -4.85802094e-32 | 4.18556612e-34 | 2.41265654e-35 | -8.37356178e-36 | 6.40868585e-34 | 3.41812727e-34 |
| x^14 y^1 | -1.26480599e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^12 y^3 | -2.83350034e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^10 y^5 | -7.90818614e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^8 y^7 | -7.59247942e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^6 y^9 | 3.20227297e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^4 y^11 | 1.13904543e-40 | 0 | 0 |  |  |  |  |  |  |  |
| x^2 y^13 | 7.84876975e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^0 y^15 | 1.6589155e-41 | 0 | 0 |  |  |  |  |  |  |  |
| x^16 y^0 | -1.01570835e-44 | 0 | 0 |  |  |  |  |  |  |  |
| x^14 y^2 | -1.10607557e-43 | 0 | 0 |  |  |  |  |  |  |  |
| x^12 y^4 | -5.34690554e-43 | 0 | 0 |  |  |  |  |  |  |  |
| x^10 y^6 | -1.25422813e-42 | 0 | 0 |  |  |  |  |  |  |  |
| x^8 y^8 | -1.76071049e-42 | 0 | 0 |  |  |  |  |  |  |  |
| x^6 y^10 | -1.35061054e-42 | 0 | 0 |  |  |  |  |  |  |  |
| x^4 y^12 | -5.21059182e-43 | 0 | 0 |  |  |  |  |  |  |  |
| x^2 y^14 | -7.02519947e-44 | 0 | 0 |  |  |  |  |  |  |  |
| x^0 y^16 | -7.91158758e-45 | 0 | 0 |  |  |  |  |  |  |  |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 14.12499901 | 0 | 0 | decenter first |
| 3 | 0 | 0 | -14.12499901 | 0 | 0 | tilts first |
| 4 | 0 | 202.29481132 | 36.95215262 | 180.00000000 | 0 | decenter first |
| 6 | 0 | -202.29481132 | -36.95215262 | -180.00000000 | 0 | tilts first |
| 7 | 0 | 231.66148179 | 208.26345756 | 0 | 0 | decenter first |
| 9 | 0 | -231.66148179 | -208.26345756 | 0 | 0 | tilts first |
| 10 | 0 | -207.63742504 | 102.76327555 | 0 | 0 | decenter first |
| 12 | 0 | 207.63742504 | -102.76327555 | 0 | 0 | tilts first |
| 13 | 0 | -198.51055106 | 72.26003214 | 0 | 0 | decenter first |
| 15 | 0 | 198.51055106 | -72.26003214 | 0 | 0 | tilts first |
| 16 | 0 | -106.26479039 | 44.44889698 | 0 | 0 | decenter first |
| 18 | 0 | 106.26479039 | -44.44889698 | 0 | 0 | tilts first |
| 19 | 0 | 160.17552127 | 18.86850591 | 0 | 0 | decenter first |
| 21 | 0 | -160.17552127 | -18.86850591 | 0 | 0 | tilts first |
| 22 | 0 | 753.93262524 | -6.74776434 | 0 | 0 | decenter first |
| 24 | 0 | -753.93262524 | 6.74776434 | 0 | 0 | tilts first |
| 25 | 0 | 1366.71155383 | -33.78564218 | 0 | 0 | decenter first |
| 27 | 0 | -1366.71155383 | 33.78564218 | 0 | 0 | tilts first |
| 28 | 0 | 1630.05529066 | -60.07095714 | 0 | 0 | decenter first |
| 30 | 0 | -1630.05529066 | 60.07095714 | 0 | 0 | tilts first |
| 31 | 0 | 1856.46963860 | 186.41209027 | 0 | 0 | decenter first |
| 33 | 0 | -1856.46963860 | -186.41209027 | 0 | 0 | tilts first |
| 34 | 0 | 1998.82967814 | -0.00001275 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | text |
| my | magnification | y | -8 |  | 0.02 | printed | text |
| naox | numerical aperture at the mask | x | 0.1375 |  | 0.001 | printed | calculated from the printed values at the wafer |
| naoy | numerical aperture at the mask | y | 0.06875 |  | 0.001 | printed | calculated from the printed values at the wafer |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 11.41210302 | deg | 0.01 | printed | table 5 |
| i10 | angle of incidence on mirror 10 | middle ray of the middle of the field | 14.12499901 | deg | 0.01 | printed | table 5 |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 77.89515042 | deg | 0.01 | printed | table 5 |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 75.81953462 | deg | 0.01 | printed | table 5 |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 77.14258753 | deg | 0.01 | printed | table 5 |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 77.24114222 | deg | 0.01 | printed | table 5 |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 77.17846671 | deg | 0.01 | printed | table 5 |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 75.01039813 | deg | 0.01 | printed | table 5 |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 74.48635845 | deg | 0.01 | printed | table 5 |
| i9 | angle of incidence on mirror 9 | middle ray of the middle of the field | 0.01345953 | deg | 0.01 | printed | table 5 |

## Printed but not compared

- The reflectance, table 5. The powers, table 2. The error of the wavefront.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.038 um (rms) in the middle of the field. At the edges and corners it is up to 11 um. At
  the wafer that is about four to eight times less. The magnification comes out as 1/4.000 in x and
  1/8.000 in y, the angle of the middle ray at the mask as 5.000 deg.
- The middle ray meets every mirror at its vertex, within 5e-06 mm. That tests the places and tilts
  of all mirrors.
