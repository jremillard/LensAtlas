# Projection optics for extreme ultraviolet lithography, 10 freeform mirrors, 4x in x and 8x in y, NA 0.55

- lens: US10254653B2/figure-5
- source: US10254653B2
- example: FIG. 5, tables 1 to 7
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

- Object at a distance of 736.26370956 from surface 1. The object of this table is the wafer.
- Numerical aperture at the object 0.55.
- Fields, object height in mm as (x, y): (0, 0), (13, -1.043), (0, 0.6), (0, -0.6). The field of the
  wafer is 26 mm wide in x and 1.2 mm in y. It is an arc: its middle line is y = -0.0061725 x².
- The middle of the light cone at the wafer is at a right angle to it.
- Stop: surface 17. It is the plane "Aperture" of table 4a, between mirrors 5 and 6. Its edge is a
  polygon, printed in table 6 of the patent. A second stop beside it blocks the middle, table 7.
- Wavelengths: 0.0135 um. The main one is 0.0135 um.
- Image: the last surface, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | coordinate break |  | 0 |  |  |
| 2 | biconic with XY polynomial | y: -778.5928237, x: -869.3080100 | 0 | mirror | mirror 10 |
| 3 | coordinate break |  | -617.82234303 |  |  |
| 4 | coordinate break |  | 0 |  |  |
| 5 | biconic with XY polynomial | y: 384.2214696, x: 2602.0496747 | 0 | mirror | mirror 9 |
| 6 | coordinate break |  | 1053.11890522 |  |  |
| 7 | coordinate break |  | 0 |  |  |
| 8 | biconic with XY polynomial | y: 30510.8098846, x: -718.2470514 | 0 | mirror | mirror 8 |
| 9 | coordinate break |  | 205.70265084 |  |  |
| 10 | coordinate break |  | 0 |  |  |
| 11 | biconic with XY polynomial | y: 16042.2750216, x: -752.1182438 | 0 | mirror | mirror 7 |
| 12 | coordinate break |  | 328.14928254 |  |  |
| 13 | coordinate break |  | 0 |  |  |
| 14 | biconic with XY polynomial | y: -3670.6088227, x: -3270.4125599 | 0 | mirror | mirror 6 |
| 15 | coordinate break |  | 96.24638162 |  |  |
| 16 | coordinate break |  | 0 |  |  |
| 17 | sphere | infinity | 0 | air | stop |
| 18 | coordinate break |  | 56.70010619 |  |  |
| 19 | coordinate break |  | 0 |  |  |
| 20 | biconic with XY polynomial | y: -5765.5741935, x: -39785.3326866 | 0 | mirror | mirror 5 |
| 21 | coordinate break |  | -79.65903312 |  |  |
| 22 | coordinate break |  | 0 |  |  |
| 23 | biconic with XY polynomial | y: -10216.6190309, x: -16034.7922775 | 0 | mirror | mirror 4 |
| 24 | coordinate break |  | -153.95685311 |  |  |
| 25 | coordinate break |  | 0 |  |  |
| 26 | biconic with XY polynomial | y: -3930.1905682, x: 9574.6132714 | 0 | mirror | mirror 3 |
| 27 | coordinate break |  | -264.31003969 |  |  |
| 28 | coordinate break |  | 0 |  |  |
| 29 | biconic with XY polynomial | y: 1485.2462497, x: 5696.9592961 | 0 | mirror | mirror 2 |
| 30 | coordinate break |  | -850.24783230 |  |  |
| 31 | coordinate break |  | 0 |  |  |
| 32 | biconic with XY polynomial | y: -1297.6261153, x: -2733.3789956 | 0 | mirror | mirror 1 |
| 33 | coordinate break |  | 1796.30908092 |  |  |
| 34 | coordinate break |  | 0 |  |  |
| 35 | sphere | infinity |  |  | image of this table, the mask |

| term | surface 2 | surface 5 | surface 8 | surface 11 | surface 14 | surface 20 | surface 23 | surface 26 | surface 29 | surface 32 |
|---|---|---|---|---|---|---|---|---|---|---|
| K | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| x^2 y^1 | -3.50115108e-09 | -9.7790374e-07 | 6.28851853e-07 | -3.70935649e-07 | 1.14204884e-07 | -6.97621412e-08 | 6.03925095e-09 | 3.26239122e-08 | 1.59791032e-09 | -1.07227904e-08 |
| x^0 y^3 | -4.92545176e-09 | -1.07564728e-06 | 4.92758814e-08 | 5.18161693e-07 | -2.58530033e-08 | 1.64595109e-07 | -6.94662012e-09 | -2.27145809e-07 | -1.40795422e-06 | 2.08293311e-08 |
| x^4 y^0 | -1.56874319e-11 | 7.64407422e-10 | 1.46961089e-10 | 1.80413353e-10 | -1.14685523e-10 | 3.9764206e-10 | 5.54884567e-11 | 7.60877141e-11 | 2.24741119e-11 | -4.23699194e-12 |
| x^2 y^2 | -4.83471482e-11 | 4.1944661e-09 | -9.90784074e-10 | -1.45283618e-09 | -4.06990977e-11 | 9.23529251e-11 | 2.52583724e-11 | 1.46695947e-10 | -7.62544795e-11 | -9.10151978e-13 |
| x^0 y^4 | -1.4150121e-11 | 2.20249239e-09 | 5.26676904e-10 | 1.9262961e-09 | -1.07013295e-10 | 4.76744117e-12 | -2.15044807e-10 | -2.96089016e-10 | 5.24306931e-09 | -9.57929038e-11 |
| x^4 y^1 | -1.22638717e-14 | -1.6991744e-12 | -1.76931806e-13 | 1.00096242e-12 | -2.00016603e-14 | -2.76247582e-14 | -1.9407843e-13 | -1.10665551e-13 | 4.41314287e-13 | 1.00115091e-14 |
| x^2 y^3 | -1.82295329e-14 | -5.09302083e-12 | 1.63225989e-12 | -1.13644156e-11 | 2.28346094e-13 | 2.0990975e-13 | 1.78662307e-13 | -5.57607359e-14 | 2.4313786e-12 | -2.28938701e-14 |
| x^0 y^5 | -1.04417542e-14 | -4.99474166e-12 | 3.00741879e-12 | 1.28051975e-11 | 3.41794261e-14 | 6.73454787e-13 | -2.16511379e-13 | -2.02465861e-12 | -1.61840093e-11 | 6.5030622e-14 |
| x^6 y^0 | -3.14425027e-17 | 1.74605563e-15 | -6.95881583e-16 | 8.3715012e-17 | 2.98259863e-16 | 3.50187845e-16 | -4.1439186e-16 | 5.95471784e-17 | 1.65281042e-16 | -2.44883504e-18 |
| x^4 y^2 | -1.18753568e-16 | 1.51762355e-14 | 2.51525789e-15 | 1.77779173e-14 | -2.04228461e-16 | 5.46941646e-16 | 9.4251442e-17 | -1.12423275e-16 | -2.11123946e-15 | 1.95331906e-17 |
| x^2 y^4 | -1.1247438e-16 | 3.06218684e-14 | 2.2933979e-15 | -5.64470665e-14 | -5.08222775e-16 | 4.10735525e-16 | 2.60263465e-17 | 1.73026522e-15 | -1.45428371e-14 | 3.53111902e-17 |
| x^0 y^6 | -2.96708004e-17 | 4.99892752e-14 | 1.92742933e-14 | -1.43209502e-14 | -1.69707722e-16 | 1.32927647e-15 | -2.55509799e-15 | -7.08053399e-16 | 3.46493571e-14 | -6.39800102e-16 |
| x^6 y^1 | -1.93233858e-20 | -1.18614919e-17 | 1.08654612e-17 | -1.11998186e-17 | -2.61830238e-19 | -1.03955351e-18 | 5.29272828e-19 | -5.40817519e-20 | -7.55616992e-19 | -3.21472327e-21 |
| x^4 y^3 | -4.77737566e-20 | -5.71762455e-17 | -2.18043452e-18 | 1.05022686e-16 | 1.30229376e-18 | 6.21046279e-19 | -6.91917763e-19 | -1.61040978e-18 | 3.77666807e-18 | 4.15965877e-20 |
| x^2 y^5 | -4.65969274e-20 | -1.72770763e-16 | 4.0159214e-17 | 2.95463553e-18 | 7.79927697e-19 | 1.93127092e-18 | 2.85395117e-18 | -4.13936099e-18 | 6.33486623e-17 | -2.58607064e-19 |
| x^0 y^7 | -1.52531921e-20 | -6.29688126e-17 | 1.07460038e-16 | 2.14030511e-16 | 4.60656386e-19 | 3.560526e-18 | -4.96927209e-18 | -3.49881437e-17 | 3.46409803e-17 | 3.80225246e-19 |
| x^8 y^0 | -4.9177484e-23 | 2.78158452e-21 | 8.64817602e-21 | 2.44510815e-21 | 1.01255465e-22 | 5.36113636e-21 | 6.83763591e-22 | -7.57909981e-22 | 2.95766307e-22 | 1.2674299e-24 |
| x^6 y^2 | -2.3529495e-22 | 9.90406032e-20 | -3.7077501e-20 | -8.10017031e-20 | -1.09878129e-21 | 4.88286477e-21 | -2.13234959e-21 | 3.4854016e-21 | 4.95952942e-21 | -9.81796216e-25 |
| x^4 y^4 | -3.67477654e-22 | 4.04108731e-19 | 1.90111998e-19 | 1.1541444e-19 | -3.86591836e-21 | 5.01325612e-21 | 7.22731509e-21 | -7.38743374e-22 | 5.0046765e-20 | -2.01060919e-22 |
| x^2 y^6 | -2.41658412e-22 | 9.13512927e-19 | 2.84898021e-19 | 5.82969588e-19 | -4.75815597e-21 | 1.61685259e-20 | 2.09286651e-20 | 4.40416504e-20 | -1.3911305e-19 | -9.42925968e-22 |
| x^0 y^8 | -5.28774981e-23 | 3.9970345e-20 | 4.28073704e-19 | 3.82357565e-18 | 3.34054543e-22 | 1.57036302e-20 | -5.85604547e-20 | 3.74858983e-20 | -9.88543639e-19 | -4.11392945e-21 |
| x^8 y^1 | -2.53619074e-26 | -5.52648347e-23 | -2.18242805e-23 | 3.67742759e-23 | 3.42907869e-24 | -1.66098704e-23 | 6.43248577e-24 | 9.63273701e-24 | 4.88317263e-24 | 5.46178217e-26 |
| x^6 y^3 | -9.35727071e-26 | -3.06649246e-22 | 8.15300946e-22 | 6.05641891e-23 | 1.04056835e-23 | 1.06940695e-23 | -1.58441497e-25 | -7.55811815e-24 | -4.2542718e-23 | 6.20216864e-26 |
| x^4 y^5 | -1.407507e-25 | -1.63453782e-21 | 1.45607087e-21 | -2.94108386e-21 | 1.73293359e-23 | -3.20443027e-23 | -1.56411013e-24 | -1.94301035e-23 | -7.69586872e-22 | 2.14560789e-24 |
| x^2 y^7 | -9.62763512e-26 | -1.19312316e-21 | -2.22879735e-23 | -6.59269155e-20 | 3.7771892e-24 | 2.26337849e-23 | -2.19059644e-23 | -1.39352362e-22 | -8.37467611e-22 | 8.83279357e-24 |
| x^0 y^9 | -3.38598262e-26 | -1.32098082e-20 | 5.29578348e-21 | -6.05261138e-20 | -2.31850349e-24 | 4.27395429e-23 | -3.01080627e-22 | -1.62085554e-22 | 5.43128229e-21 | 6.68083614e-23 |
| x^10 y^0 | -7.28461816e-29 | 1.63707168e-25 | -1.63052539e-25 | -3.07155576e-26 | 1.08429738e-25 | -5.7022116e-26 | -4.31558591e-26 | 1.30815384e-27 | 7.93299714e-27 | -6.06665142e-29 |
| x^8 y^2 | -3.89709184e-28 | 5.17135447e-25 | -8.23822216e-25 | -3.72656739e-25 | -2.23882015e-27 | -2.18952932e-26 | 3.18795075e-26 | -4.60436614e-26 | -8.0344969e-28 | 6.72747508e-28 |
| x^6 y^4 | -8.10206805e-28 | 1.79799522e-24 | -5.3386535e-24 | -8.63020098e-24 | -5.2563985e-26 | 1.42738106e-26 | -1.45255838e-25 | 3.00241314e-26 | 2.98448401e-26 | 9.174949e-27 |
| x^4 y^6 | -8.06594025e-28 | -1.67157766e-24 | -2.63267781e-23 | 1.37802616e-22 | -2.03526409e-26 | -1.3400957e-25 | -5.17891518e-25 | -1.07582737e-25 | 6.21693076e-24 | 5.18881245e-26 |
| x^2 y^8 | -3.63229095e-28 | 1.85929763e-23 | 1.4978656e-23 | 2.67412096e-22 | 4.44652791e-26 | -2.11929073e-25 | -9.52938201e-25 | 1.35257242e-24 | 1.79376848e-23 | 2.18172279e-25 |
| x^0 y^10 | -6.94305626e-29 | 1.37596582e-22 | 1.60652574e-22 | 1.83670311e-23 | -2.65638153e-27 | -3.61780494e-25 | -3.92684321e-25 | 1.42144281e-25 | 6.20066641e-23 | -1.60516545e-25 |
| x^10 y^1 | -5.17390636e-32 | -4.73635713e-28 | -2.50723659e-27 | 2.01045404e-28 | 1.16463062e-28 | -9.62937695e-29 | -1.14006341e-28 | -6.10553014e-29 | -4.8721203e-29 | -5.07419186e-31 |
| x^8 y^3 | -2.76133587e-31 | -9.68441245e-27 | -3.18583903e-26 | 4.23996647e-27 | 1.69101472e-28 | -1.66256514e-28 | -1.3403719e-28 | 1.78125834e-28 | 2.57661074e-28 | -6.7941363e-31 |
| x^6 y^5 | -5.75470516e-31 | -6.55981608e-26 | -1.33755802e-25 | -1.12510374e-25 | -2.4234926e-29 | 6.82413726e-28 | -3.59493083e-28 | -4.52829735e-28 | 3.53707362e-27 | -1.74665297e-29 |
| x^4 y^7 | -5.37198691e-31 | -2.14552978e-25 | -4.67020493e-26 | 1.2655875e-24 | -1.14315405e-28 | 2.05563097e-27 | 1.60006756e-27 | -9.51584504e-28 | -3.93778871e-26 | -2.26352087e-28 |
| x^2 y^9 | -2.15218576e-31 | -1.77890928e-25 | 1.60245075e-24 | 1.15062152e-23 | -2.14241103e-28 | -8.81664434e-28 | 8.12793081e-27 | -1.49319185e-26 | -1.39599626e-25 | -1.56132886e-27 |
| x^0 y^11 | 2.61002136e-32 | 2.52802452e-24 | 2.4414866e-24 | 1.49164327e-23 | 2.42309874e-28 | -6.98448231e-28 | 6.05291213e-27 | -5.94534387e-26 | -1.70087313e-24 | -5.75078714e-27 |
| x^12 y^0 | -1.33351127e-34 | -3.40975628e-30 | 5.11409407e-30 | 5.09922795e-31 | -2.70326053e-30 | 1.63047582e-30 | 4.68845287e-31 | 1.1876792e-32 | -8.867378e-32 | 4.80076165e-34 |
| x^10 y^2 | -1.0054419e-33 | 8.63348315e-30 | 7.37254112e-29 | 8.13481643e-30 | -5.19309314e-31 | -2.55061914e-31 | 3.62849118e-31 | 1.22291807e-31 | 3.97705432e-32 | -9.70304619e-33 |
| x^8 y^4 | -2.92630151e-33 | 1.48899099e-28 | 3.49120412e-29 | 7.20263484e-28 | -1.40971342e-31 | -7.88723541e-31 | 2.8946197e-30 | -2.0159866e-33 | -2.92658857e-31 | -1.40701044e-31 |
| x^6 y^6 | -4.57056217e-33 | 1.03301246e-27 | 1.71797008e-27 | -1.41044744e-27 | 1.31966847e-30 | 6.65035053e-30 | 1.05806179e-29 | 4.14509233e-30 | -1.9866676e-29 | -7.97696523e-31 |
| x^4 y^8 | -4.09582323e-33 | 3.39897352e-27 | 1.12084792e-26 | -4.27948507e-26 | -1.78133453e-31 | 1.98171259e-29 | 3.90741277e-29 | 2.17039478e-29 | 9.23876488e-29 | -4.88432697e-30 |
| x^2 y^10 | -2.04237423e-33 | -4.15113593e-27 | 2.61828937e-26 | -2.33726115e-25 | -2.19627873e-30 | 1.4940962e-29 | 6.77151397e-29 | 8.29600294e-29 | -1.42395946e-28 | -1.79588468e-29 |
| x^0 y^12 | -3.57674802e-34 | -2.2979605e-26 | 1.89501924e-26 | -1.60918106e-25 | 5.71949542e-31 | 2.50340365e-29 | -5.19333773e-29 | 3.55804272e-28 | 1.58363793e-26 | 1.6486908e-29 |
| x^12 y^1 | 6.41185373e-39 | 4.74563151e-33 | 6.71528349e-32 | -9.92597124e-33 | -2.06384653e-33 | 1.7958732e-33 | 6.48128342e-34 | 4.76107907e-35 | 1.4337662e-34 | 2.48841996e-36 |
| x^10 y^3 | 1.76112217e-37 | 1.45876695e-31 | 8.28287721e-31 | -6.80777127e-31 | -2.32035657e-33 | 1.18993647e-33 | 8.09440725e-34 | -1.27977811e-33 | -1.98985191e-33 | 5.84056891e-36 |
| x^8 y^5 | 5.5411331e-37 | 1.42275073e-30 | 6.82286679e-30 | -7.95434859e-30 | -4.83315819e-34 | -4.72101252e-33 | 3.72660414e-34 | 4.63315852e-34 | -1.97598786e-32 | 1.86712201e-34 |
| x^6 y^7 | 8.68097577e-37 | 9.13558631e-30 | 4.30994562e-29 | 3.68480874e-29 | 3.74828503e-33 | -3.45232856e-32 | -2.0200799e-34 | 9.06913701e-33 | 1.78724463e-31 | 2.27321062e-33 |
| x^4 y^9 | 3.42223873e-37 | 3.51677458e-29 | 1.32672418e-28 | 3.69646028e-28 | 4.72979312e-34 | -4.98195809e-32 | -1.37280642e-31 | -2.20197055e-31 | 1.38421441e-30 | 1.73055737e-32 |
| x^2 y^11 | -7.04829093e-38 | 4.95216183e-29 | 1.65234363e-28 | 1.8079515e-27 | 4.97237132e-33 | 6.06049519e-32 | -6.74863143e-32 | 1.11311398e-31 | 7.2961796e-30 | 9.02658619e-32 |
| x^0 y^13 | -1.81548666e-37 | -1.5700553e-28 | 7.44056128e-29 | 1.73878827e-28 | -4.10351172e-33 | 6.76934322e-32 | -5.77905012e-31 | -1.65281364e-31 | -6.93095163e-29 | 2.13388526e-31 |
| x^14 y^0 | 1.55137664e-40 | 4.41526468e-35 | -8.48895624e-35 | -2.4962474e-37 | 1.85872349e-35 | -1.55540897e-35 | -1.51737981e-36 | 1.31694944e-37 | 2.35455933e-37 | -1.40276955e-39 |
| x^12 y^2 | 5.82808475e-40 | -1.23424716e-34 | -1.6612053e-33 | 2.68999959e-34 | 5.30576886e-36 | 5.9762438e-36 | -5.04387069e-36 | 8.86231792e-37 | 4.22965359e-37 | 6.6231595e-38 |
| x^10 y^4 | 2.44087528e-39 | -3.19549581e-33 | 5.55352481e-33 | 2.55096101e-33 | 1.36308121e-35 | 1.14874935e-35 | -1.65804642e-35 | 2.46082309e-36 | 7.14026917e-36 | 1.24643269e-36 |
| x^8 y^6 | 5.93840503e-39 | -3.09982368e-32 | 4.5754064e-32 | 4.70398078e-32 | -3.18539277e-35 | -3.45968317e-35 | -9.58931818e-35 | -2.70484671e-35 | 1.548961e-35 | 7.52164967e-36 |
| x^6 y^8 | 8.8212298e-39 | -1.72638685e-31 | 2.02996025e-31 | -3.65950224e-31 | 4.08064679e-36 | -3.57260831e-34 | -1.42091054e-34 | -4.49614897e-35 | -1.39836488e-33 | 4.07853266e-35 |
| x^4 y^10 | 8.63860896e-39 | -4.69214518e-31 | 4.39727396e-31 | -2.69573984e-31 | -1.49121892e-35 | -4.50161712e-34 | -1.01035364e-33 | 6.52656741e-34 | -7.91692777e-33 | 2.69022864e-34 |
| x^2 y^12 | 5.12960062e-39 | 1.36535167e-31 | 3.69770347e-31 | -7.25231228e-30 | 3.57447477e-35 | -1.64662987e-34 | -8.16033736e-34 | -1.24041683e-33 | -2.56592926e-32 | 7.8624425e-34 |
| x^0 y^14 | 1.0702848e-39 | 1.55656455e-30 | 1.18279441e-31 | 5.11134204e-30 | -1.46095543e-35 | -1.98834381e-34 | -1.3759859e-33 | -3.94755303e-33 | 1.19798385e-31 | -5.86612928e-34 |
| x^14 y^1 | -3.06949325e-43 | -8.94064247e-38 | 0 |  |  |  |  |  |  | -6.36706031e-42 |
| x^12 y^3 | -2.18028671e-42 | -2.46553946e-36 | 0 |  |  |  |  |  |  | -8.27274432e-42 |
| x^10 y^5 | -6.86344939e-42 | -2.34166186e-35 | 0 |  |  |  |  |  |  | -5.76519274e-40 |
| x^8 y^7 | -1.22750442e-41 | -1.49148863e-34 | 0 |  |  |  |  |  |  | -8.11565956e-39 |
| x^6 y^9 | -1.25985922e-41 | -6.69544608e-34 | 0 |  |  |  |  |  |  | -7.13938807e-38 |
| x^4 y^11 | -6.60294366e-42 | -2.18823933e-33 | 0 |  |  |  |  |  |  | -4.17623634e-37 |
| x^2 y^13 | -1.87633758e-42 | -3.84766887e-33 | 0 |  |  |  |  |  |  | -1.90619557e-36 |
| x^0 y^15 | -1.60470913e-43 | 2.36306182e-33 | 0 |  |  |  |  |  |  | -2.82473216e-36 |
| x^16 y^0 | -8.76656405e-46 | -1.96833702e-40 | 0 |  |  |  |  |  |  | 1.11197415e-45 |
| x^14 y^2 | -6.55036406e-45 | 1.86248388e-39 | 0 |  |  |  |  |  |  | -1.81264814e-43 |
| x^12 y^4 | -2.70449789e-44 | 4.46630844e-38 | 0 |  |  |  |  |  |  | -4.08868567e-42 |
| x^10 y^6 | -6.29281844e-44 | 4.28810046e-37 | 0 |  |  |  |  |  |  | -2.96820411e-41 |
| x^8 y^8 | -9.0993377e-44 | 2.74468914e-36 | 0 |  |  |  |  |  |  | -1.30720619e-40 |
| x^6 y^10 | -8.52048374e-44 | 1.13033506e-35 | 0 |  |  |  |  |  |  | -9.2106426e-40 |
| x^4 y^12 | -5.26001056e-44 | 2.65031009e-35 | 0 |  |  |  |  |  |  | -5.73880943e-39 |
| x^2 y^14 | -2.06603634e-44 | 1.59603141e-35 | 0 |  |  |  |  |  |  | -1.35075947e-38 |
| x^0 y^16 | -3.67734069e-45 | -2.36167036e-35 | 0 |  |  |  |  |  |  | 3.90453273e-39 |

| coordinate break | decenter x | decenter y | tilt x (deg) | tilt y (deg) | tilt z (deg) | order |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 7.74064239 | 0 | 0 | decenter first |
| 3 | 0 | 0 | -7.74064239 | 0 | 0 | tilts first |
| 4 | 0 | 171.11999157 | 195.48128477 | 0 | 0 | decenter first |
| 6 | 0 | -171.11999157 | -195.48128477 | 0 | 0 | tilts first |
| 7 | 0 | -120.56531282 | 88.46172756 | 0 | 0 | decenter first |
| 9 | 0 | 120.56531282 | -88.46172756 | 0 | 0 | tilts first |
| 10 | 0 | -51.50722742 | 53.18367431 | 0 | 0 | decenter first |
| 12 | 0 | 51.50722742 | -53.18367431 | 0 | 0 | tilts first |
| 13 | 0 | 418.44349985 | 22.66975270 | 0 | 0 | decenter first |
| 15 | 0 | -418.44349985 | -22.66975270 | 0 | 0 | tilts first |
| 16 | 0 | 942.11125520 | -85.31587976 | 0 | 180.00000000 | decenter first |
| 18 | 0 | -942.11125520 | 85.31587976 | 0 | -180.00000000 | tilts first |
| 19 | 0 | 1250.61134458 | -0.02667676 | 0 | 0 | decenter first |
| 21 | 0 | -1250.61134458 | 0.02667676 | 0 | 0 | tilts first |
| 22 | 0 | 1681.77019009 | -21.21335393 | 0 | 0 | decenter first |
| 24 | 0 | -1681.77019009 | 21.21335393 | 0 | 0 | tilts first |
| 25 | 0 | 1928.54516765 | -44.01331845 | 0 | 0 | decenter first |
| 27 | 0 | -1928.54516765 | 44.01331845 | 0 | 0 | tilts first |
| 28 | 0 | 2106.37111455 | -66.62640557 | 0 | 0 | decenter first |
| 30 | 0 | -2106.37111455 | 66.62640557 | 0 | 0 | tilts first |
| 31 | 0 | 2299.77363692 | 183.87102353 | 0 | 0 | decenter first |
| 33 | 0 | -2299.77363692 | -183.87102353 | 0 | 0 | tilts first |
| 34 | 0 | 2459.22890232 | -0.07275151 | 0 | 0 | decenter first |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| mx | magnification | x | 4 |  | 0.02 | printed | table 1 |
| my | magnification | y | -8 |  | 0.02 | printed | table 1 |
| naox | numerical aperture at the mask | x | 0.1375 |  | 0.001 | printed | calculated from the printed values at the wafer |
| naoy | numerical aperture at the mask | y | 0.06875 |  | 0.001 | printed | calculated from the printed values at the wafer |
| i1 | angle of incidence on mirror 1 | middle ray of the middle of the field | 8.94377505 | deg | 0.01 | printed | table 5 |
| i10 | angle of incidence on mirror 10 | middle ray of the middle of the field | 7.74064239 | deg | 0.01 | printed | table 5 |
| i2 | angle of incidence on mirror 2 | middle ray of the middle of the field | 79.44120415 | deg | 0.01 | printed | table 5 |
| i3 | angle of incidence on mirror 3 | middle ray of the middle of the field | 77.94570873 | deg | 0.01 | printed | table 5 |
| i4 | angle of incidence on mirror 4 | middle ray of the middle of the field | 79.25432675 | deg | 0.01 | printed | table 5 |
| i5 | angle of incidence on mirror 5 | middle ray of the middle of the field | 79.55899609 | deg | 0.01 | printed | table 5 |
| i6 | angle of incidence on mirror 6 | middle ray of the middle of the field | 77.74457445 | deg | 0.01 | printed | table 5 |
| i7 | angle of incidence on mirror 7 | middle ray of the middle of the field | 71.74150395 | deg | 0.01 | printed | table 5 |
| i8 | angle of incidence on mirror 8 | middle ray of the middle of the field | 72.98044279 | deg | 0.01 | printed | table 5 |
| i9 | angle of incidence on mirror 9 | middle ray of the middle of the field | 0.00000085 | deg | 0.01 | printed | table 5 |

## Printed but not compared

- The reflectance, table 5. The powers, table 2. The error of the wavefront.

## Notes

- The numbers were typed in by an AI from the patent's text and tested with an independent ray
  tracer. Traced backwards from a point of the wafer, the rays of the full cone meet at the mask
  within 0.07 um (rms) in the middle of the field. At the edges and corners it is up to 19 um. At
  the wafer that is about four to eight times less. The magnification comes out as 1/4.000 in x and
  1/8.000 in y, the angle of the middle ray at the mask as 5.000 deg.
- The middle ray meets every mirror at its vertex, within 9e-06 mm. That tests the places and tilts
  of all mirrors.
