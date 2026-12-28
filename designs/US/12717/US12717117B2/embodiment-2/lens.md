# Miniature camera lens, 6 elements, 3.38 mm, f/2.4

- lens: US12717117B2/embodiment-2
- source: US12717117B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.38
- f_number: 2.4
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.38 mm at f/2.4, with a half field of 43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.3333 | 0.2 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.5457 | 0.771 | air | asphere |
| 3 | infinity | 0.026 | air | stop |
| 4 | 9.0909 | 0.593 | 1.544 / 56 | element 2, asphere |
| 5 | -2.4875 | 0.1 | air | asphere |
| 6 | infinity | 4.2 | 1.803 / 46.8 |  |
| 7 | infinity | 0.5 | air |  |
| 8 | 5.8904 | 0.26 | 1.686 / 18.4 | element 3, asphere |
| 9 | 2.3443 | 0.03 | air | asphere |
| 10 | 2.3817 | 1.393 | 1.544 / 56 | element 4, asphere |
| 11 | 9.5238 | 0.1 | air | asphere |
| 12 | infinity | 0.992 | air |  |
| 13 | 3.2436 | 1.8 | 1.544 / 56 | element 5, asphere |
| 14 | -3.043 | 0.16 | air | asphere |
| 15 | 1.5746 | 0.482 | 1.686 / 18.4 | element 6, asphere |
| 16 | 0.9725 | 0.957 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.201 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | -6.6228593E-02 | 6.660303E-02 | -9.3475454E-02 | 9.8817744E-02 | -6.9380249E-02 | 2.8150595E-02 | -4.9336209E-03 |
| 2 | -6.3976 | 1.2651691E-01 | -8.0597327E-02 | 1.8113552E-02 | 9.8102967E-02 | -1.7110685E-01 | 1.308486E-01 | -3.8360603E-02 |
| 4 | 37.0953 | -1.9039611E-03 | -1.659535E-03 | -3.330226E-03 | 2.1667379E-02 | -4.9906122E-02 | 5.6363118E-02 | -2.2858352E-02 |
| 5 | -0.761654 | -1.7067005E-02 | 1.2440428E-02 | -4.6873122E-02 | 8.9855546E-02 | -1.0231636E-01 | 6.4202772E-02 | -1.6084886E-02 |
| 8 | -27.603 | -6.2593476E-02 | 1.2700725E-01 | -1.2168303E-01 | 6.6047049E-02 | -2.0032438E-02 | 1.78652E-03 | 1.0847965E-03 |
| 9 | -7.17426 | -8.524706E-02 | 1.7002233E-01 | -1.6445842E-01 | 9.8917369E-02 | -3.9729754E-02 | 1.083157E-02 | -1.9800636E-03 |
| 10 | -9.77197 | 1.149874E-02 | -7.8184184E-04 | -1.3267935E-02 | 1.5020615E-02 | -8.0272904E-03 | 2.5056533E-03 | -4.8384285E-04 |
| 11 | -90 | 3.4473282E-02 | -5.6715852E-02 | 2.9527151E-02 | -9.2406806E-03 | 1.8487963E-03 | -2.2222492E-04 | 1.2261558E-05 |
| 13 | -9.06815 | 5.8640775E-02 | -2.8348061E-02 | 1.11321E-02 | -3.847313E-03 | 9.5001095E-04 | -1.5021748E-04 | 1.4496648E-05 |
| 14 | -5.47659 | 2.7989837E-02 | 5.7515836E-03 | -9.0678307E-03 | 2.861551E-03 | -3.0472972E-04 | -3.434248E-05 | 1.4396791E-05 |
| 15 | -1.45981 | -9.9132813E-02 | 2.0928582E-02 | -1.3366178E-02 | 8.0458026E-03 | -2.6387959E-03 | 5.101367E-04 | -6.0618335E-05 |
| 16 | -1.67628 | -1.0759804E-01 | 1.6299444E-02 | 2.9196927E-03 | -1.7967984E-03 | 3.6470679E-04 | -3.8753819E-05 | 2.1304413E-06 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 |
| 8 | -4.9366001E-04 | 9.6153848E-05 | -9.5383318E-06 | 3.9205515E-07 |
| 9 | 2.324136E-04 | -1.5837645E-05 | 4.7647075E-07 | 0 |
| 10 | 5.7276652E-05 | -3.8283814E-06 | 1.1106928E-07 | 0 |
| 11 | 1.5210025E-07 | -3.4027586E-08 | 0 | 0 |
| 13 | -7.8151669E-07 | 1.8021255E-08 | 0 | 0 |
| 14 | -1.8296425E-06 | 1.0913454E-07 | -2.5652794E-09 | 0 |
| 15 | 4.3608919E-06 | -1.7423134E-07 | 2.9639857E-09 | 0 |
| 16 | -4.7496774E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.52 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.66 | mm | 0.0293 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.46 | mm | 0.0437 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.21 | mm | 0.0257 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
