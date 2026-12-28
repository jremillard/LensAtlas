# Projection optics for extreme ultraviolet lithography, 10 freeform mirrors, 4x in x and 8x in y, NA 0.55

- lens: US10254653B2/figure-2
- source: US10254653B2
- example: FIG. 2, tables 1 to 7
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
SMT, from the patent "Imaging optical unit for imaging an object field into an image field, and
projection exposure apparatus including such an imaging optical unit". The picture is four times
smaller in x and eight times smaller in y. The mirrors are biconic surfaces with an XY polynomial up
to order 16, symmetric in x, with up to 77 coefficients each. The light grazes 7 of the mirrors and
meets the other 3 nearly head-on.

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

- Object at a distance of 682.54910274 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.55.
- Fields, object height in mm as (x, y): (0, 0), (13, -1.043), (0, 0.6), (0, -0.6). The field of the
  wafer is 26 mm wide in x and 1.2 mm in y. It is an arc: its middle line is y = -0.0061725 x².
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: surface 17. It lies between mirrors 5 and 6. Its edge and the edge of the part in the middle
  that it blocks are curves in space, printed in tables 6 and 7 of the patent.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -745.0944866, x: -822.0391694 | 0 | mirror | mirror 10 |
| 3 | coordinate break |  | -537.25701808 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: 428.1801828, x: 5428.3780482 | 0 | mirror | mirror 9 |
| 6 | coordinate break |  | 1011.23484662 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 10617.6367533, x: -682.4490198 | 0 | mirror | mirror 8 |
| 9 | coordinate break |  | 238.63949183 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: -72426.2221876, x: -824.9942389 | 0 | mirror | mirror 7 |
| 12 | coordinate break |  | 425.07866857 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -4166.4289960, x: -4087.4276655 | 0 | mirror | mirror 6 |
| 15 | coordinate break |  | 209.32393478 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | stop |
| 18 | coordinate break |  | 147.76835703 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | biconic with XY polynomial | y: -5962.0536517, x: 6430.4369302 | 0 | mirror | mirror 5 |
| 21 | coordinate break |  | -3.62111828 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | biconic with XY polynomial | y: -15936.1600783, x: 1927998.93098 | 0 | mirror | mirror 4 |
| 24 | coordinate break |  | -106.52181197 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | biconic with XY polynomial | y: -3872.4920654, x: 61326.6945678 | 0 | mirror | mirror 3 |
| 27 | coordinate break |  | -226.47801438 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | biconic with XY polynomial | y: 1252.5250662, x: 9298.4261196 | 0 | mirror | mirror 2 |
| 30 | coordinate break |  | -737.38123379 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | biconic with XY polynomial | y: -1235.3843127, x: -2958.7393791 | 0 | mirror | mirror 1 |
| 33 | coordinate break |  | 1828.45885689 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 20 | surface 23 | surface 26 | surface 29 | surface 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^1 | 7.59561009e-09 | -1.19177033e-06 | 5.54997227e-07 | -3.1340404e-07 | 1.35287185e-07 | -2.62002062e-08 | -6.81580208e-09 | 4.77227006e-08 | 1.80052827e-08 | -9.49003659e-09 |
| x^0 y^3 | -6.17967923e-09 | -1.42046134e-06 | 1.98239928e-07 | 5.79256608e-07 | -1.39363488e-08 | 9.90693269e-08 | -2.25247271e-08 | -2.50332776e-07 | -1.5897532e-06 | 3.07193009e-08 |
| x^4 y^0 | -1.167041e-11 | 6.47623499e-10 | 7.77846837e-11 | 1.40347959e-10 | 1.70420567e-12 | 4.15575016e-10 | -1.79825558e-12 | 9.14107547e-11 | 8.09785691e-11 | -8.91262932e-12 |
| x^2 y^2 | -7.35665349e-11 | 4.28782292e-09 | -6.83063172e-10 | -1.47065796e-09 | -1.79581243e-11 | 9.79308809e-11 | -9.17958602e-14 | 5.62224913e-11 | 2.30460463e-10 | -1.13758617e-11 |
| x^0 y^4 | -3.23120308e-11 | 3.9252927e-09 | 9.24231955e-10 | 1.3453307e-09 | -8.23743298e-11 | 1.99536062e-13 | -1.2807517e-10 | -2.56233324e-10 | 5.89246016e-09 | -1.21700955e-10 |
| x^4 y^1 | -8.03639272e-15 | -2.16430637e-12 | 3.54075231e-13 | 8.67891282e-13 | 1.38567624e-13 | -2.21691313e-13 | -1.35864855e-13 | 9.66129034e-15 | 3.91670202e-13 | 7.60923595e-15 |
| x^2 y^3 | -2.06825179e-14 | -8.06283678e-12 | 4.76535109e-13 | -8.32975575e-12 | 1.76087962e-13 | 2.06413215e-13 | 5.78649145e-14 | 2.09706737e-13 | 5.34285417e-13 | -3.99711358e-14 |
| x^0 y^5 | -1.62936876e-14 | -5.59600456e-12 | 4.76262966e-12 | 1.13878406e-11 | 3.44898684e-14 | 2.69841551e-13 | -2.37870869e-13 | -2.27559538e-12 | -1.82965502e-11 | 8.41607327e-14 |
| x^6 y^0 | -3.13127772e-17 | 1.26888436e-15 | -1.94102344e-16 | 2.34274578e-18 | 7.01120328e-17 | 5.85148086e-16 | -5.03388139e-16 | 6.42611824e-18 | 1.90700914e-16 | -4.16246415e-18 |
| x^4 y^2 | -1.85374575e-16 | 1.38192332e-14 | -7.92445209e-16 | 1.28381118e-14 | -5.02897048e-17 | 5.37230528e-16 | -9.55277193e-18 | 2.73042231e-17 | -2.54646577e-15 | 2.26653042e-17 |
| x^2 y^4 | -2.07270045e-16 | 2.85005583e-14 | -1.31972871e-16 | -4.47305169e-14 | -3.93398589e-16 | 3.98906992e-16 | 3.34585921e-17 | 3.26568385e-16 | -5.32389404e-15 | 3.87395288e-17 |
| x^0 y^6 | -6.93618689e-17 | 4.38316209e-14 | 2.77921488e-14 | 1.69149633e-15 | -9.860191e-17 | 6.42052433e-16 | -1.2974972e-15 | 3.57453712e-16 | 3.49809571e-14 | -8.16460404e-16 |
| x^6 y^1 | -2.46301384e-20 | -9.09940987e-18 | 3.75702546e-18 | -7.08200417e-18 | 3.02460634e-19 | -7.28197823e-19 | 2.77482397e-19 | 2.99079615e-19 | 2.23894036e-19 | -2.63873242e-21 |
| x^4 y^3 | -6.41372794e-20 | -4.5605694e-17 | -1.30280294e-18 | 6.99791979e-17 | 1.06124123e-18 | 8.41172933e-19 | -8.56146007e-19 | -1.97192241e-18 | 7.50780376e-18 | 7.25194268e-21 |
| x^2 y^5 | -7.52551053e-20 | -1.58013183e-16 | 1.49190752e-17 | -9.18154271e-17 | 4.36407254e-19 | 1.55913103e-18 | 3.01055654e-19 | 3.4495392e-18 | 3.15087397e-17 | -4.32824596e-19 |
| x^0 y^7 | -2.75825038e-20 | -7.20345575e-17 | 1.6943071e-16 | 2.38841451e-16 | 2.09962046e-19 | 1.33260902e-18 | -3.69149641e-18 | -3.77345722e-17 | 2.49491199e-17 | 9.64157893e-19 |
| x^8 y^0 | -5.37238002e-23 | 4.05367876e-22 | 7.70463206e-22 | 2.07181756e-21 | -4.39142639e-21 | -1.6017644e-21 | 2.65124644e-21 | 5.30483872e-22 | -9.79523506e-22 | 1.48063571e-23 |
| x^6 y^2 | -3.95381455e-22 | 6.83731083e-20 | -1.96698939e-20 | -4.75222454e-20 | -8.27891722e-22 | 3.10914655e-21 | -5.46646926e-22 | 5.48873916e-22 | 2.27635583e-21 | -1.6894394e-23 |
| x^4 y^4 | -6.96244222e-22 | 3.38190484e-19 | 6.40290038e-21 | 3.01628341e-19 | -2.92032152e-21 | 2.10790363e-21 | 2.2168182e-21 | 3.840318e-21 | 2.56933038e-20 | -3.50470157e-22 |
| x^2 y^6 | -5.21487827e-22 | 7.29074558e-19 | 1.11504556e-19 | -8.44315543e-19 | -2.50009361e-21 | 5.86576134e-21 | 3.76939335e-21 | 9.07536816e-21 | -4.83398272e-20 | -2.03042038e-22 |
| x^0 y^8 | -1.34959021e-22 | 3.50809955e-19 | 9.60273288e-19 | 5.45071272e-19 | -1.65718978e-21 | 3.0232953e-21 | -1.86457946e-20 | 9.63668394e-20 | -5.45493641e-19 | -6.10889397e-21 |
| x^8 y^1 | -5.91785289e-26 | -4.58241546e-23 | 1.26095833e-23 | 9.84751469e-24 | -6.28524288e-24 | 6.30486276e-24 | 5.24731609e-24 | 2.5631708e-25 | -3.20750645e-24 | -1.31684509e-27 |
| x^6 y^3 | -1.49617548e-25 | -2.61245246e-22 | 1.60323716e-22 | -3.31300798e-22 | 5.88641092e-24 | -5.80921568e-25 | 4.86264022e-24 | 1.51330483e-24 | -4.38348996e-23 | 3.02885549e-26 |
| x^4 y^5 | -2.56839452e-25 | -1.30349394e-21 | 2.18286385e-22 | 1.60018067e-21 | 8.88580637e-24 | -3.73224821e-24 | -1.82040473e-26 | -3.97798774e-23 | -6.42761819e-22 | 1.50022249e-24 |
| x^2 y^7 | -1.81238889e-25 | -6.17578113e-22 | -4.22912447e-22 | -1.49156749e-20 | 1.0312708e-23 | 2.13966448e-23 | 1.13009972e-23 | -1.73488434e-23 | -7.42447451e-22 | -5.54826497e-24 |
| x^0 y^9 | -7.35409036e-26 | -7.03044681e-21 | 4.72760558e-21 | -6.02161594e-21 | -4.24623113e-25 | 2.32274629e-23 | -6.22344466e-23 | -6.35455496e-22 | 2.12120942e-21 | 4.23012006e-23 |
| x^10 y^0 | -1.5007842e-28 | 1.20610026e-25 | 2.45668115e-28 | -2.20639347e-26 | 1.04413245e-25 | 6.94071335e-26 | -5.6662751e-26 | -9.53950513e-27 | 1.92131492e-26 | -1.88656326e-28 |
| x^8 y^2 | -6.52632447e-28 | 2.48535225e-25 | 7.93364406e-26 | 1.89155613e-25 | 2.32469014e-27 | -4.62405e-27 | -6.52204912e-27 | -8.08699015e-28 | 9.13682672e-27 | 7.50832301e-28 |
| x^6 y^4 | -1.53511583e-27 | 7.13043882e-25 | 5.25292027e-25 | -3.42825341e-24 | -1.81332709e-26 | -1.49726766e-27 | -2.68165153e-26 | -2.96986005e-26 | 2.68813966e-25 | 8.67296427e-27 |
| x^4 y^6 | -1.68489496e-27 | -8.22311668e-24 | -1.33723344e-24 | 4.88548936e-23 | -2.93409303e-26 | 5.75560211e-26 | -5.34696982e-26 | -1.24373567e-25 | 5.60581756e-24 | 3.36303254e-26 |
| x^2 y^8 | -8.76982094e-28 | -2.39063206e-25 | -9.40665782e-24 | 2.20317132e-24 | -4.64804559e-27 | 1.8916126e-25 | -9.24872883e-26 | -3.0952415e-25 | 4.68928507e-24 | 8.34019597e-26 |
| x^0 y^10 | -1.70785567e-28 | 5.68827539e-24 | 5.26704248e-23 | 1.98540374e-22 | 8.76350391e-26 | 2.32815141e-25 | -3.01545302e-25 | -9.31651538e-26 | 4.9930005e-23 | -5.35649647e-25 |
| x^10 y^1 | 6.98211817e-32 | 6.03172492e-29 | -4.17178867e-28 | 8.07299964e-29 | 1.35769109e-28 | -2.20093457e-28 | -7.16203673e-29 | 1.82453847e-29 | 2.71289579e-29 | -8.65571939e-33 |
| x^8 y^3 | -4.7125227e-31 | -5.01560548e-27 | -3.16044938e-27 | 1.99668103e-27 | 8.15161626e-29 | 9.94130808e-29 | -6.67462975e-29 | -6.69383027e-30 | 2.7415079e-28 | -2.89230437e-30 |
| x^6 y^5 | -1.07904671e-30 | -3.6564895e-26 | -1.23790518e-26 | -8.70533717e-26 | 1.51629822e-28 | 3.44776655e-28 | -3.91374995e-29 | -1.03144138e-28 | 6.79064423e-29 | -2.73336712e-29 |
| x^4 y^7 | -1.15295936e-30 | -1.43791476e-25 | -3.12653239e-27 | 2.1240469e-25 | -1.71630005e-28 | 4.44179448e-28 | -7.40659943e-29 | 8.70571645e-28 | -3.9179368e-26 | -1.24809951e-28 |
| x^2 y^9 | -5.40809988e-31 | -5.38749394e-26 | 2.63972545e-25 | 5.93838164e-25 | -3.30050148e-28 | -1.23472447e-28 | -6.94142135e-28 | 3.60168545e-27 | -5.78212519e-26 | -3.2040601e-28 |
| x^0 y^11 | 5.74595716e-32 | 1.17541858e-24 | 8.9201918e-25 | 8.26112935e-25 | 1.18311748e-28 | -1.61332177e-28 | -1.91855995e-27 | -4.10222726e-26 | -1.64936448e-24 | -1.22368962e-27 |
| x^12 y^0 | -1.72065347e-34 | -1.80558412e-30 | -1.73387342e-31 | 3.16769159e-31 | -1.14694865e-30 | -6.16362578e-31 | 5.04286053e-31 | 6.03170016e-32 | -1.3868818e-31 | 1.04788846e-33 |
| x^10 y^2 | -2.61593158e-33 | 6.14017128e-30 | -1.41360533e-31 | -4.40542213e-31 | -2.37986663e-31 | 2.12868021e-31 | 2.39232162e-31 | -4.12626061e-32 | -1.55612342e-31 | -8.78177755e-33 |
| x^8 y^4 | -7.59270432e-33 | 1.14077832e-28 | -2.47093107e-29 | 1.51291736e-28 | -1.74643498e-31 | 6.14815897e-31 | 4.80826798e-31 | 5.04668712e-31 | -2.30893545e-30 | -1.19638938e-31 |
| x^6 y^6 | -1.27658562e-32 | 9.64247712e-28 | 2.81462628e-30 | -4.56348886e-28 | 1.33256532e-31 | 7.5688032e-31 | 3.6212218e-31 | 4.35794799e-30 | -2.76456591e-30 | -6.21594271e-31 |
| x^4 y^8 | -1.16778869e-32 | 2.81211322e-27 | 1.02972785e-27 | -1.47625002e-27 | 9.7899966e-31 | -6.18045007e-31 | 3.97153357e-30 | 4.9603724e-30 | 1.48879199e-28 | -2.38551896e-30 |
| x^2 y^10 | -5.66756592e-33 | -2.37387626e-28 | 5.86153499e-27 | -2.09750998e-26 | 2.11514184e-32 | -4.43988247e-30 | 1.4192188e-30 | 1.98634517e-29 | 1.20402881e-27 | -3.13914924e-30 |
| x^0 y^12 | -1.16036421e-33 | 4.01969657e-28 | 8.31485561e-27 | -3.13102466e-26 | -2.37554977e-30 | -4.75711732e-30 | -1.11362398e-29 | 3.78574516e-28 | 1.98557688e-26 | 3.19984707e-29 |
| x^12 y^1 | -5.06043217e-37 | -6.13309682e-33 | 5.54160746e-33 | -4.12844674e-33 | -1.03001112e-33 | 1.45522221e-33 | 4.4205472e-34 | -1.09205305e-34 | -1.37766474e-34 | 1.16289294e-37 |
| x^10 y^3 | 4.38076529e-37 | 3.69118814e-32 | 4.91610866e-32 | -1.16018183e-31 | -2.41855973e-34 | -1.09144759e-33 | 3.22514903e-34 | -6.84731866e-35 | -1.40137894e-33 | 2.62069946e-35 |
| x^8 y^5 | 5.0293366e-37 | 6.69529176e-31 | 3.26156085e-31 | 1.14422228e-31 | -2.06083988e-33 | -3.29107344e-33 | 1.1716091e-34 | 6.76421975e-34 | 1.6988262e-33 | 3.42335672e-34 |
| x^6 y^7 | 1.09675852e-36 | 4.79090217e-30 | 2.48876295e-30 | 4.92624469e-32 | -1.82557551e-33 | -3.73868154e-33 | -1.07007682e-33 | -5.34712961e-33 | 1.08683924e-31 | 1.84194813e-33 |
| x^4 y^9 | 1.04217188e-36 | 1.70057971e-29 | 1.17292031e-29 | 2.5557089e-29 | 5.09427205e-33 | -1.7462798e-33 | 6.26665774e-33 | -9.27174473e-32 | 7.96489557e-31 | 9.57587784e-33 |
| x^2 y^11 | -3.05640297e-37 | -9.11259717e-30 | 4.02030804e-29 | 1.4088188e-28 | 4.74548242e-33 | 1.61691781e-32 | 2.22416397e-32 | -1.204422e-32 | -1.00300479e-29 | 3.03868144e-33 |
| x^0 y^13 | -8.01140127e-37 | -9.50716715e-29 | 3.72614845e-29 | 2.60040854e-28 | -1.92999857e-33 | 1.08678166e-32 | -3.20471058e-32 | -8.3878196e-31 | -1.09064529e-28 | 5.60304989e-32 |
| x^14 y^0 | 2.43051957e-40 | 1.81108887e-35 | 1.48296038e-36 | -9.81057755e-37 | 4.25801007e-36 | 2.85309864e-36 | -1.90445089e-36 | -1.02129599e-37 | 3.96432147e-37 | -2.13609687e-39 |
| x^12 y^2 | 3.46214151e-39 | -7.04483078e-35 | -4.17109372e-35 | 7.97530998e-35 | 1.87178727e-36 | -1.98939532e-36 | -1.56025862e-36 | 2.36644674e-37 | 1.20962825e-36 | 5.33232238e-38 |
| x^10 y^4 | 1.133791e-38 | -1.72065752e-33 | 3.31038732e-34 | -3.89519861e-34 | 1.15967982e-36 | -7.17267354e-36 | -3.46402682e-36 | -1.56907564e-36 | 1.12989419e-35 | 9.59790795e-37 |
| x^8 y^6 | 2.93088638e-38 | -2.48878155e-32 | 3.23600692e-33 | 3.86044968e-33 | 8.24232024e-36 | -1.0299072e-35 | 6.03624666e-36 | -2.4846533e-35 | -3.4314462e-35 | 5.98820678e-36 |
| x^6 y^8 | 3.88912762e-38 | -1.30148605e-31 | 1.31843764e-32 | -1.91026134e-32 | -3.78900617e-36 | -2.12821395e-36 | -3.9474095e-35 | -3.1675326e-35 | -1.02169171e-33 | 2.69619845e-35 |
| x^4 y^10 | 3.1050795e-38 | -2.35354704e-31 | 3.60231946e-32 | -4.31893614e-32 | -2.33761849e-35 | 2.80213497e-35 | -6.76215332e-36 | 2.56229693e-34 | -6.38341573e-33 | 8.83369102e-35 |
| x^2 y^12 | 1.43129644e-38 | 7.77010646e-32 | 9.47529027e-32 | -3.78137324e-31 | -2.56053801e-36 | 1.06932752e-34 | 5.59159869e-35 | -4.89077515e-34 | 2.89783305e-32 | 1.42066402e-34 |
| x^0 y^14 | 2.75428522e-39 | 7.22333019e-32 | 6.4548391e-32 | -7.49161891e-31 | 2.43676088e-35 | 9.30564684e-35 | -3.73650661e-35 | -2.13674351e-33 | 2.28957713e-31 | -1.4409403e-33 |
| x^14 y^1 | 1.37666925e-43 | 3.45037391e-38 | 0 |  |  |  |  |  |  | -1.26097283e-42 |
| x^12 y^3 | -4.99513875e-42 | -6.15580923e-37 | 0 |  |  |  |  |  |  | -6.97372247e-41 |
| x^10 y^5 | -1.60772039e-41 | -9.29396055e-36 | 0 |  |  |  |  |  |  | -1.30218358e-39 |
| x^8 y^7 | -2.91572729e-41 | -7.44976477e-35 | 0 |  |  |  |  |  |  | -7.42449901e-39 |
| x^6 y^9 | -3.32978221e-41 | -3.54700943e-34 | 0 |  |  |  |  |  |  | -5.35218027e-38 |
| x^4 y^11 | -2.17433993e-41 | -8.73189441e-34 | 0 |  |  |  |  |  |  | -1.73751077e-37 |
| x^2 y^13 | -5.89068623e-42 | 4.26657992e-34 | 0 |  |  |  |  |  |  | -1.69978425e-37 |
| x^0 y^15 | 3.91052027e-43 | 3.02191312e-33 | 0 |  |  |  |  |  |  | -4.00667525e-37 |
| x^16 y^0 | -1.86049826e-45 | -7.73091643e-41 | 0 |  |  |  |  |  |  | -9.25027199e-46 |
| x^14 y^2 | -2.07787002e-44 | 8.6514443e-40 | 0 |  |  |  |  |  |  | -1.39746666e-43 |
| x^12 y^4 | -8.42360789e-44 | 1.48526056e-38 | 0 |  |  |  |  |  |  | -2.84029421e-42 |
| x^10 y^6 | -2.15483226e-43 | 2.6152836e-37 | 0 |  |  |  |  |  |  | -2.25579428e-41 |
| x^8 y^8 | -3.3067953e-43 | 1.90462418e-36 | 0 |  |  |  |  |  |  | -1.00279788e-40 |
| x^6 y^10 | -3.13907312e-43 | 6.6877486e-36 | 0 |  |  |  |  |  |  | -4.53773919e-40 |
| x^4 y^12 | -1.89667844e-43 | 9.16712464e-36 | 0 |  |  |  |  |  |  | -1.58311764e-39 |
| x^2 y^14 | -6.71152562e-44 | -2.56154469e-36 | 0 |  |  |  |  |  |  | -1.41999236e-39 |
| x^0 y^16 | -1.01446084e-44 | -4.24198041e-36 | 0 |  |  |  |  |  |  | 2.17050522e-38 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 12.45206393 | 0 | 0 | decenter first |
| 3 | 0 | 0 | -12.45206393 | 0 | 0 | tilts first |
| 4 | 0 | 249.43345277 | 204.90412786 | 0 | 0 | decenter first |
| 6 | 0 | -249.43345277 | -204.90412786 | 0 | 0 | tilts first |
| 7 | 0 | -220.05468953 | 98.09246024 | 0 | 0 | decenter first |
| 9 | 0 | 220.05468953 | -98.09246024 | 0 | 0 | tilts first |
| 10 | 0 | -183.45583878 | 63.07895508 | 0 | 0 | decenter first |
| 12 | 0 | 183.45583878 | -63.07895508 | 0 | 0 | tilts first |
| 13 | 0 | 243.45008686 | 33.07124029 | 0 | 0 | decenter first |
| 15 | 0 | -243.45008686 | -33.07124029 | 0 | 0 | tilts first |
| 16 | 0 | 781.29871330 | -86.59033686 | 0 | 180.00000000 | decenter first |
| 18 | 0 | -781.29871330 | 86.59033686 | 0 | -180.00000000 | tilts first |
| 19 | 0 | 1160.98299518 | 10.44403163 | 0 | 0 | decenter first |
| 21 | 0 | -1160.98299518 | -10.44403163 | 0 | 0 | tilts first |
| 22 | 0 | 1710.86880274 | -9.94193456 | 0 | 0 | decenter first |
| 24 | 0 | -1710.86880274 | 9.94193456 | 0 | 0 | tilts first |
| 25 | 0 | 2011.56754641 | -32.00064460 | 0 | 0 | decenter first |
| 27 | 0 | -2011.56754641 | 32.00064460 | 0 | 0 | tilts first |
| 28 | 0 | 2242.07573615 | -55.28668769 | 0 | 0 | decenter first |
| 30 | 0 | -2242.07573615 | 55.28668769 | 0 | 0 | tilts first |
| 31 | 0 | 2569.16681637 | 195.20719385 | 0 | 0 | decenter first |
| 33 | 0 | -2569.16681637 | -195.20719385 | 0 | 0 | tilts first |
| 34 | 0 | 2361.06513202 | 11.49304323 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | table 1 |
| my | magnification | y | -8 |  | 0.02 | printed | table 1 |
| naox | numerical aperture at the mask | x | 0.1375 |  | 0.001 | printed | calculated from the printed values at the wafer |
| naoy | numerical aperture at the mask | y | 0.06875 |  | 0.001 | printed | calculated from the printed values at the wafer |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 8.71415063 | deg | 0.01 | printed | table 5 |
| i10 | angle of incidence on mirror 10 | middle ray of the middle of the field | 12.45206393 | deg | 0.01 | printed | table 5 |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 79.20803217 | deg | 0.01 | printed | table 5 |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 77.50592474 | deg | 0.01 | printed | table 5 |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 80.43536522 | deg | 0.01 | printed | table 5 |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 79.17866859 | deg | 0.01 | printed | table 5 |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 78.19412274 | deg | 0.01 | printed | table 5 |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 71.79816246 | deg | 0.01 | printed | table 5 |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 73.18833238 | deg | 0.01 | printed | table 5 |
| i9 | angle of incidence on mirror 9 | middle ray of the middle of the field | 0.00000000 | deg | 0.01 | printed | table 5 |

## Printed but not compared

- The reflectance, table 5. The powers, table 2. The error of the wavefront.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.078 um (rms) in the middle of the field. At the edges and corners it is up to 154 um. At
  the wafer that is about four to eight times less. The magnification comes out as 1/4.000 in x and
  1/8.000 in y, the angle of the middle ray at the mask as 5.000 deg.
- The middle ray meets every mirror at its vertex, within 1e-06 mm. That tests the places and tilts
  of all mirrors.
