# Zoom lens, 12 elements, 29.1 to 114.997 mm, f/4.46 to 15.21

- lens: US6342972B1/example-1
- source: US6342972B1
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 114.997
- f_number: 4.46 to 15.21
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 12
elements and 6 aspheric surfaces. The focal length is 29.1 to 114.997 mm at f/4.46 to 15.21. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 29.1 | 4.465 | not given | 2 | 1.1371 | 9.016 | 7.799525 |
| 2 | 64.999 | 8.924 | not given | 8.8087 | 1.645 | 4.0613 | 35.650216 |
| 3 | 114.997 | 15.214 | not given | 10.8378 | 0.77 | 2.2023 | 73.666302 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -60.9583 | 1.55 | 1.497 / 81.54 | element 1 |
| 2 | -30.6163 | 0.1 | air | asphere |
| 3 | -35.9542 | 0.65 | 1.81835 / 31.25 | element 2 |
| 4 | 26.1973 | 1.55 | 1.80518 / 25.42 | element 3 |
| 5 | 163.2541 | 0.1 | air |  |
| 6 | 14.4671 | 1.7712 | 1.788 / 47.37 | element 4, asphere |
| 7 | 34.3824 | d7 | air |  |
| 8 | -14.9121 | 1 | 1.801 / 34.97 | element 5 |
| 9 | 11.5354 | 0.2937 | air |  |
| 10 | 14.1635 | 1.8252 | 1.7847 / 26.29 | element 6 |
| 11 | -22.0243 | 0.8841 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 10.7374 | 2.1563 | 1.48749 / 70.23 | element 7 |
| 14 | -56.1446 | 1.5243 | air | asphere |
| 15 | -198.3484 | 1 | 1.80518 / 25.42 | element 8 |
| 16 | 11.1282 | 2.6888 | 1.58267 / 46.42 | element 9 |
| 17 | -14.8104 | d17 | air | asphere |
| 18 | -10.72 | 1 | 1.6968 / 55.53 | element 10, asphere |
| 19 | -20.6408 | 3.2243 | 1.84666 / 23.78 | element 11 |
| 20 | -11.8992 | 0.229 | air |  |
| 21 | -12.6565 | 1.2 | 1.741 / 52.64 | element 12, asphere |
| 22 | 110.686 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -1.3688E-05 | 3.6198E-09 | 3.2152E-09 | -3.6846E-11 |
| 6 | 0 | -1.0954E-05 | 7.1218E-09 | 2.4759E-09 | -2.8532E-11 |
| 14 | 0 | -8.1462E-05 | -2.25E-06 | -1.877E-08 | 4.8543E-10 |
| 17 | 0 | 2.7459E-04 | 3.6486E-06 | 2.844E-08 | 2.0101E-09 |
| 18 | 0 | 2.1043E-04 | 1.4156E-06 | -1.5481E-08 | -1.0481E-10 |
| 21 | 0 | -3.7836E-05 | -3.0347E-07 | -5.0482E-09 | 1.1249E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 64.999 | mm | 0.26 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.651 | mm | 0.143 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 114.997 | mm | 0.46 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.668 | mm | 0.295 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
