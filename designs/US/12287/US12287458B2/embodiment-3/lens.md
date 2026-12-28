# Camera lens, 5 elements, 31.06 mm, f/3.4

- lens: US12287458B2/embodiment-3
- source: US12287458B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 31.06
- f_number: 3.4
- half_field_deg: 12
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 5 elements
and 10 aspheric surfaces. The focal length is 31.06 mm at f/3.4, with a half field of 12 degrees.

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
- Half field: 12.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.375 | 3.6 | 1.545 / 56.1 | element 1, asphere |
| 2 | 7417.427 | 0.054 | air | asphere |
| 3 | infinity | 1.595 | air | stop |
| 4 | -186.848 | 1.607 | 1.679 / 18.4 | element 2, asphere |
| 5 | 12.193 | 0.536 | air | asphere |
| 6 | -41.424 | 2.982 | 1.651 / 21.5 | element 3, asphere |
| 7 | -15.189 | 0.13 | air | asphere |
| 8 | 6.199 | 1.047 | 1.66 / 20.4 | element 4, asphere |
| 9 | 5.798 | 0.805 | air | asphere |
| 10 | 4.83 | 0.75 | 1.534 / 56 | element 5, asphere |
| 11 | 4.548 | 10 | air | asphere |
| 12 | infinity | 0.56 | 1.517 / 64.2 |  |
| 13 | infinity | 8.214 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.37059 | -2.384E-05 | -5.5416E-06 | 2.9208E-07 | -1.9716E-08 | 5.0832E-10 | -7.372E-12 | 0 |
| 2 | -90 | -9.5852E-05 | 4.1681E-06 | 1.8694E-08 | -4.2064E-08 | 1.3514E-09 | -1.4466E-11 | 0 |
| 4 | -18.251 | -2.0123E-03 | 2.3585E-04 | -1.6869E-05 | 7.0885E-07 | -1.7836E-08 | 2.0009E-10 | 0 |
| 5 | -11.307 | -3.816E-03 | 5.1289E-04 | -4.4473E-05 | 2.1848E-06 | -5.594E-08 | 5.3627E-10 | 0 |
| 6 | -43.094 | -4.1435E-04 | 2.184E-04 | -2.3805E-05 | 1.2412E-06 | -2.313E-08 | -2.5683E-10 | 8.9508E-12 |
| 7 | -77.206 | 5.4668E-04 | 2.6392E-06 | -2.9809E-06 | 5.5885E-07 | -3.6933E-08 | 1.2583E-09 | -1.8223E-11 |
| 8 | -4.2992 | 1.0492E-03 | -1.543E-04 | 1.6736E-05 | -1.0873E-06 | 4.1635E-08 | -7.7782E-10 | 4.3106E-12 |
| 9 | -12.143 | 1.8323E-03 | -2.2306E-04 | 2.5659E-05 | -2.1316E-06 | 1.0798E-07 | -2.7107E-09 | 2.3726E-11 |
| 10 | -6.2975 | -8.7351E-04 | -1.853E-04 | 2.1446E-05 | -1.688E-06 | 9.4639E-08 | -2.8539E-09 | 3.2775E-11 |
| 11 | -3.3277 | -2.1803E-03 | 1.8304E-05 | -3.6513E-07 | 1.7755E-07 | -7.3825E-09 | 1.3052E-12 | 2.6832E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.06 | mm | 0.124 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 19.06 | mm | 0.152 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -16.8 | mm | 0.134 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 35.26 | mm | 0.282 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3414.06 | mm | 27.3 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1968.95 | mm | 15.8 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 3564.63): near-afocal meniscus; the radii and index
  printed to three or four figures are too coarse for f4=3414 (calc 3565).
