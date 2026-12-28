# Wide-angle lens, 4 elements, 1.08 mm, f/1.8

- lens: US12596239B2/embodiment-3
- source: US12596239B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.08
- f_number: 1.8
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 1.08 mm at f/1.8, with a half field of 47.5
degrees.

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
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.558 | 0.252 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.323 | 0.211 | air | asphere |
| 3 | infinity | 0.189 | air | stop |
| 4 | -1.285 | 0.462 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.523 | 0.008 | air | asphere |
| 6 | infinity | 0.139 | air |  |
| 7 | 0.734 | 1.137 | 1.544 / 55.9 | element 3, asphere |
| 8 | -0.488 | 0.075 | air | asphere |
| 9 | -0.311 | 0.25 | 1.686 / 18.4 | element 4, asphere |
| 10 | -0.609 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.522 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 13.62 | 1.9094E+00 | -8.8997E+00 | 6.6353E+01 | -4.2811E+02 | 1.929E+03 | -5.5627E+03 | 9.6952E+03 |
| 2 | 0 | 2.1577E+00 | 4.5063E+01 | -1.5347E+03 | 3.0562E+04 | -3.8177E+05 | 3.0709E+06 | -1.5281E+07 |
| 4 | 0 | -3.0374E-01 | 3.3218E+00 | -1.3304E+02 | 2.8676E+03 | -4.1311E+04 | 3.7402E+05 | -2.0483E+06 |
| 5 | 0 | -2.1792E+00 | 3.6854E+00 | 9.1385E+01 | -1.6484E+03 | 1.3509E+04 | -6.4315E+04 | 1.8081E+05 |
| 7 | -10.34 | 1.0209E+00 | -7.7973E+00 | 4.5118E+01 | -1.862E+02 | 5.2096E+02 | -9.5562E+02 | 1.0953E+03 |
| 8 | -6.3167 | -2.1911E+00 | 2.5205E+01 | -1.8787E+02 | 8.4945E+02 | -2.4067E+03 | 4.3212E+03 | -4.7873E+03 |
| 9 | -2.6175 | 1.2995E-01 | 8.7626E+00 | -9.1224E+01 | 4.7853E+02 | -1.4862E+03 | 2.8558E+03 | -3.3608E+03 |
| 10 | -1.1672 | 2.0493E+00 | -4.2529E+00 | 9.2188E+00 | -1.1944E+01 | 1.212E+01 | -2.8694E+01 | 5.2739E+01 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -9.2168E+03 | 3.63E+03 |
| 2 | 4.2755E+07 | -5.1128E+07 |
| 4 | 6.2177E+06 | -8.0669E+06 |
| 5 | -2.7856E+05 | 1.8131E+05 |
| 7 | -7.0767E+02 | 1.9605E+02 |
| 8 | 2.9903E+03 | -8.0563E+02 |
| 9 | 2.2344E+03 | -6.4575E+02 |
| 10 | -4.3331E+01 | 1.2614E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.08 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -47.6 | mm | 0.381 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.8 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.41 | mm | 0.0113 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
