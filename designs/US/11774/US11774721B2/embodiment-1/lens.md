# Miniature camera lens, 10 elements, 7.37 mm, f/1.49

- lens: US11774721B2/embodiment-1
- source: US11774721B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.37
- f_number: 1.49
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing unit and electronic device". It has 10 elements and 20 aspheric surfaces.
The focal length is 7.37 mm at f/1.49, with a half field of 39.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.856 | air | stop |
| 2 | 3.514 | 1.13 | 1.545 / 56.1 | element 1, asphere |
| 3 | 24.0021 | 0.1 | air | asphere |
| 4 | 8.1991 | 0.367 | 1.679 / 18.4 | element 2, asphere |
| 5 | 5.291 | 0.398 | air | asphere |
| 6 | infinity | 0.156 | air |  |
| 7 | 13.2628 | 0.28 | 1.701 / 14.9 | element 3, asphere |
| 8 | 9.7652 | 0.16 | air | asphere |
| 9 | infinity | 0.046 | air |  |
| 10 | 16.7741 | 0.496 | 1.544 / 56 | element 4, asphere |
| 11 | -24.4404 | 0.066 | air | asphere |
| 12 | -12.7462 | 0.28 | 1.587 / 28.3 | element 5, asphere |
| 13 | -455.213 | 0.089 | air | asphere |
| 14 | -149.2481 | 0.735 | 1.544 / 56 | element 6, asphere |
| 15 | -26.2467 | 0.223 | air | asphere |
| 16 | 30.4099 | 0.477 | 1.587 / 28.3 | element 7, asphere |
| 17 | 18.5566 | 0.17 | air | asphere |
| 18 | 5.0429 | 0.606 | 1.562 / 44.6 | element 8, asphere |
| 19 | 7.3421 | 0.397 | air | asphere |
| 20 | 3.0724 | 0.628 | 1.544 / 56 | element 9, asphere |
| 21 | 4.2758 | 0.991 | air | asphere |
| 22 | -11.5576 | 0.72 | 1.534 / 56 | element 10, asphere |
| 23 | 5.7768 | 0.5 | air | asphere |
| 24 | infinity | 0.21 | 1.517 / 64.2 |  |
| 25 | infinity | 0.278 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.690423 | 1.2983374E-03 | 6.8736491E-04 | -3.1165687E-04 | 7.7919386E-05 | -1.0393063E-05 | 5.6604963E-07 | 0 |
| 3 | -16.3198 | 1.3509565E-02 | -1.0026935E-02 | 3.7703329E-03 | -7.6644006E-04 | 8.1869755E-05 | -3.5187221E-06 | 0 |
| 4 | -1.78458 | 1.7359448E-02 | -1.4211708E-02 | 5.4990501E-03 | -1.0948409E-03 | 1.138592E-04 | -4.7507924E-06 | 0 |
| 5 | -0.733793 | 6.7869073E-03 | -7.6982839E-03 | 2.3163033E-03 | -2.6653269E-04 | -2.0557515E-05 | 4.459507E-06 | 0 |
| 7 | -68.0415 | -6.7603019E-03 | -6.6056661E-03 | 1.4211184E-03 | 2.7558014E-04 | -1.1852506E-04 | 1.0704605E-05 | 0 |
| 8 | 10.2354 | -6.322204E-03 | -8.969287E-03 | 2.6991319E-03 | 2.4191453E-04 | -1.8514447E-04 | 2.9026795E-05 | -1.5505729E-06 |
| 10 | -99 | 9.7115898E-03 | -8.4749903E-03 | 1.1333517E-03 | 5.450428E-04 | -2.528885E-04 | 4.1175776E-05 | -2.6665994E-06 |
| 11 | 60 | 1.0165081E-02 | -2.5288668E-03 | -3.9933021E-03 | 2.2672224E-03 | -4.8830614E-04 | 4.7973626E-05 | -1.8335225E-06 |
| 12 | -48.3061 | -5.9868093E-04 | 8.6699482E-03 | -9.1731475E-03 | 3.9462678E-03 | -8.4584918E-04 | 9.0097121E-05 | -3.7844277E-06 |
| 13 | 0 | -2.6251024E-03 | 5.4604804E-03 | -4.5422233E-03 | 1.6848348E-03 | -3.4662827E-04 | 3.7130117E-05 | -1.571925E-06 |
| 14 | 0 | -5.1326048E-04 | -1.7083304E-03 | -1.5674596E-03 | 8.6904466E-04 | -1.7603833E-04 | 1.9001766E-05 | -1.0614811E-06 |
| 15 | 0 | -4.0830009E-03 | 2.6521782E-03 | -7.0835492E-03 | 3.9941956E-03 | -1.2175493E-03 | 2.3265606E-04 | -2.7496628E-05 |
| 16 | 0 | -3.694965E-03 | 1.2030326E-03 | -3.5901395E-03 | 1.4690491E-03 | -2.8153721E-04 | 2.7108263E-05 | -1.1772665E-06 |
| 17 | 0 | 3.7830163E-03 | -1.7636438E-02 | 8.4507338E-03 | -2.5679335E-03 | 5.3883474E-04 | -7.7367904E-05 | 7.0287675E-06 |
| 18 | -2.13292 | 1.9023726E-02 | -1.7554213E-02 | 6.6170259E-03 | -1.6852569E-03 | 2.9192054E-04 | -3.3435353E-05 | 2.2942506E-06 |
| 19 | 0 | -8.2182127E-03 | 5.0417274E-03 | -2.3904424E-03 | 5.6025607E-04 | -7.3192605E-05 | 4.6213244E-06 | -1.8458608E-08 |
| 20 | -1.0946 | -2.839267E-02 | -2.3990375E-03 | 2.4419987E-03 | -6.7907295E-04 | 8.9748214E-05 | -5.3677361E-06 | 3.120805E-08 |
| 21 | -1.15805 | -1.6704786E-03 | -1.1941345E-02 | 5.5208066E-03 | -1.4327095E-03 | 2.3787246E-04 | -2.6481469E-05 | 1.999888E-06 |
| 22 | -6.26306 | -1.1676537E-02 | -4.4308895E-03 | 2.1618748E-03 | -3.8467258E-04 | 3.8112263E-05 | -2.3378646E-06 | 9.213801E-08 |
| 23 | 0 | -1.3580889E-02 | -2.3434748E-03 | 1.2977476E-03 | -2.8348514E-04 | 3.795698E-05 | -3.4188466E-06 | 2.1400845E-07 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 0 | 0 | 0 | 0 |
| 14 | 2.1346136E-08 | 0 | 0 | 0 | 0 |
| 15 | 1.8205796E-06 | -5.1345677E-08 | 0 | 0 | 0 |
| 16 | 1.5503426E-08 | 0 | 0 | 0 | 0 |
| 17 | -3.5136446E-07 | 7.2027472E-09 | 0 | 0 | 0 |
| 18 | -7.9103568E-08 | 7.5936661E-10 | 1.2244325E-11 | 0 | 0 |
| 19 | -1.4854929E-08 | 7.8694586E-10 | -1.3014307E-11 | 0 | 0 |
| 20 | 1.298206E-08 | -6.2664826E-10 | 9.3102582E-12 | 0 | 0 |
| 21 | -1.0091966E-07 | 3.2493635E-09 | -6.0190284E-11 | 4.8681757E-13 | 0 |
| 22 | -2.3321034E-09 | 3.6512813E-11 | -3.2021207E-13 | 1.1940918E-15 | 0 |
| 23 | -9.3490543E-09 | 2.7965482E-10 | -5.4557923E-12 | 6.2476499E-14 | -3.1823605E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.37 | mm | 0.0295 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -23.14 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -54.63 | mm | 0.437 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.36 | mm | 0.147 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -22.34 | mm | 0.179 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 58.42 | mm | 0.467 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -82.3 | mm | 0.658 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 26.18 | mm | 0.209 | printed | TABLE-US-00001 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 16.95 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -7.11 | mm | 0.0569 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
