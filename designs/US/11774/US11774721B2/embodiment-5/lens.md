# Miniature camera lens, 10 elements, 8.25 mm, f/1.79

- lens: US11774721B2/embodiment-5
- source: US11774721B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 10
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.25
- f_number: 1.79
- half_field_deg: 44.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing unit and electronic device". It has 10 elements and 20 aspheric surfaces.
The focal length is 8.25 mm at f/1.79, with a half field of 44.1 degrees.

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
- Half field: 44.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.9 | air | stop |
| 2 | 3.1786 | 1.089 | 1.542 / 62.9 | element 1, asphere |
| 3 | 14.4996 | 0.037 | air | asphere |
| 4 | 13.7269 | 0.28 | 1.614 / 26 | element 2, asphere |
| 5 | 6.6235 | 0.44 | air | asphere |
| 6 | infinity | 0.074 | air |  |
| 7 | 14.2196 | 0.291 | 1.686 / 18.4 | element 3, asphere |
| 8 | 10.2152 | 0.149 | air | asphere |
| 9 | infinity | -0.051 | air |  |
| 10 | 22.7026 | 0.37 | 1.544 / 56 | element 4, asphere |
| 11 | -135.2214 | 0.058 | air | asphere |
| 12 | -82.4855 | 0.298 | 1.562 / 44.6 | element 5, asphere |
| 13 | 96.8992 | 0.102 | air | asphere |
| 14 | 20.9744 | 0.452 | 1.544 / 56 | element 6, asphere |
| 15 | 59.3234 | 0.547 | air | asphere |
| 16 | 12.6241 | 0.48 | 1.566 / 37.4 | element 7, asphere |
| 17 | 14.1111 | -0.561 | air | asphere |
| 18 | infinity | 1.128 | air |  |
| 19 | 6.6285 | 0.552 | 1.562 / 44.6 | element 8, asphere |
| 20 | 8.3101 | 0.496 | air | asphere |
| 21 | 4.5703 | 0.801 | 1.544 / 56 | element 9, asphere |
| 22 | 5.3345 | 0.813 | air | asphere |
| 23 | -6.0612 | 0.735 | 1.544 / 56 | element 10, asphere |
| 24 | 13.7212 | 0.5 | air | asphere |
| 25 | infinity | 0.21 | 1.517 / 64.2 |  |
| 26 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.536831 | 2.6581623E-03 | -4.3549055E-05 | 1.776409E-04 | -8.8168936E-05 | 2.1274904E-05 | -1.9833602E-06 | 0 |
| 3 | -28.4826 | 4.2055574E-03 | -7.0646187E-03 | 4.5318325E-03 | -1.2856118E-03 | 1.8385995E-04 | -1.0961526E-05 | 0 |
| 4 | 10.2752 | 3.9555112E-03 | -7.2381967E-03 | 5.3186178E-03 | -1.5725219E-03 | 2.2891407E-04 | -1.2421346E-05 | 0 |
| 5 | 4.94997 | 2.2348056E-04 | -1.8737023E-03 | 1.6807306E-03 | -5.6044521E-04 | 7.6380372E-05 | -1.9855535E-06 | 0 |
| 7 | -66.9429 | -4.8295526E-03 | -1.2610216E-02 | 8.2600251E-03 | -2.7256376E-03 | 4.8469664E-04 | -3.5474876E-05 | 0 |
| 8 | 10.4092 | -4.8474805E-03 | -9.7692064E-03 | 1.4130353E-03 | 1.9458818E-03 | -1.0168308E-03 | 2.1009429E-04 | -1.6020659E-05 |
| 10 | -17.3851 | 3.1956412E-03 | 6.5580553E-03 | -1.4354354E-02 | 9.1558057E-03 | -2.8680927E-03 | 4.5048933E-04 | -2.78838E-05 |
| 11 | -21.5767 | -6.6792828E-03 | 1.1448903E-02 | -8.1201529E-03 | 2.9736832E-03 | -5.7326102E-04 | 4.9578384E-05 | -9.3575545E-07 |
| 12 | 60 | -3.7742529E-03 | 9.1183342E-03 | -8.232403E-03 | 3.9851913E-03 | -1.0933132E-03 | 1.5710198E-04 | -9.0280587E-06 |
| 13 | 0 | 5.3368632E-03 | -4.2226793E-03 | -2.1839531E-04 | 7.8224598E-04 | -2.8565096E-04 | 4.4389453E-05 | -2.518991E-06 |
| 14 | 0 | -7.3254638E-03 | -1.7838096E-04 | -1.9798543E-03 | 1.005086E-03 | -1.8659041E-04 | 1.9701928E-05 | -1.5286605E-06 |
| 15 | 0 | -7.5580423E-03 | -3.660492E-03 | 2.2176784E-03 | -9.479821E-04 | 2.2801601E-04 | -1.976694E-05 | -8.4419364E-07 |
| 16 | 0 | -2.538783E-03 | -7.9942844E-03 | 4.4387062E-03 | -1.5119835E-03 | 2.8079321E-04 | -2.8316738E-05 | 1.4556097E-06 |
| 17 | 0 | -1.5938551E-03 | -8.9768782E-03 | 4.103374E-03 | -1.0376372E-03 | 1.3656323E-04 | -7.6800982E-06 | -4.9483997E-08 |
| 19 | -2.81906 | 6.043711E-03 | -4.406851E-03 | 2.5740958E-04 | 1.0267668E-04 | -2.5804461E-05 | 1.9784182E-06 | 1.1319565E-08 |
| 20 | 0 | 2.2836572E-03 | -2.3869968E-03 | -1.4756802E-04 | 1.3356814E-04 | -2.520244E-05 | 2.3848369E-06 | -1.1576368E-07 |
| 21 | -1.01912 | -1.8961971E-02 | -7.4072147E-04 | -6.9086028E-05 | 3.4294248E-05 | -1.6114342E-06 | -1.6039819E-07 | 2.1072408E-08 |
| 22 | -1.00787 | -7.8140588E-03 | -2.8171138E-03 | 8.1588996E-04 | -1.2847702E-04 | 1.3789318E-05 | -1.0708531E-06 | 6.0306521E-08 |
| 23 | -28.6271 | -2.6642632E-02 | 7.4324124E-03 | -1.1222739E-03 | 1.0277549E-04 | -6.0846834E-06 | 2.417817E-07 | -6.5287228E-09 |
| 24 | 0 | -2.2033076E-02 | 5.2777342E-03 | -8.6193646E-04 | 9.2343329E-05 | -6.7001101E-06 | 3.3879963E-07 | -1.2128093E-08 |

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
| 14 | 6.3663299E-08 | 0 | 0 | 0 | 0 |
| 15 | 2.1983334E-07 | -8.8802167E-09 | 0 | 0 | 0 |
| 16 | -2.9332306E-08 | 0 | 0 | 0 | 0 |
| 17 | 2.2806307E-08 | -6.6619574E-10 | 0 | 0 | 0 |
| 19 | -9.3098473E-09 | 4.7122845E-10 | -7.6950499E-12 | 0 | 0 |
| 20 | 2.2067253E-09 | 1.99526E-11 | -9.6854893E-13 | 0 | 0 |
| 21 | -9.8720355E-10 | 2.2070997E-11 | -1.9747809E-13 | 0 | 0 |
| 22 | -2.36742E-09 | 6.0375082E-11 | -8.8748348E-13 | 5.65997E-15 | 0 |
| 23 | 1.1834167E-10 | -1.3782723E-12 | 9.3126903E-15 | -2.772239E-17 | 0 |
| 24 | 3.0729194E-10 | -5.4011929E-12 | 6.2675711E-14 | -4.3149675E-16 | 1.3328178E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.25 | mm | 0.033 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.26 | mm | 0.0581 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.17 | mm | 0.169 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -54.48 | mm | 0.436 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 35.76 | mm | 0.286 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -79.26 | mm | 0.634 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 59.39 | mm | 0.475 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 189.52 | mm | 1.52 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 52.15 | mm | 0.417 | printed | TABLE-US-00012 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 42.82 | mm | 0.343 | printed | TABLE-US-00012 or the text next to it |
| f_element10 | focal length of element 10 in air |  | -7.63 | mm | 0.061 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
