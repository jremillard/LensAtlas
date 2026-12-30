# Zoom lens, 6 elements, 5.15 to 19.47 mm, f/2.54 to 6.2

- lens: US8218248B2/table-1
- source: US8218248B2
- example: TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 19.47
- f_number: 2.54 to 6.2
- half_field_deg: 40.2 to 11.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and imaging optical device
including the same". It has 6 elements and 5 aspheric surfaces. The focal length is 5.15 to 19.47 mm
at f/2.54 to 6.2, with a half field of 40.2 to 11.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 5.15 | 2.54 | 40.2 | 12.909 | 4.716 | 2.362 |
| 2 | 11.33 | 4.13 | 18.76 | 4.057 | 11.588 | 1.869 |
| 3 | 19.47 | 6.2 | 11.12 | 0.905 | 19.732 | 1.35 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.969 | 1 | 1.80470 / 40.90 | element 1, asphere |
| 2 | 5.740 | 2.12 | air | asphere |
| 3 | 8.727 | 1.5 | 1.94595 / 17.98 | element 2 |
| 4 | 13.609 | d4 | air |  |
| 5 | 5.968 | 1.491 | 1.58913 / 61.25 | element 3, asphere |
| 6 | -24.543 | 0.317 | air | asphere |
| 7 | 8.168 | 1.54 | 1.88300 / 40.81 | element 4 |
| 8 | -6.318 | 0.41 | 1.69895 / 30.05 | element 5 |
| 9 | 3.420 | 0.846 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | 34.965 | 1.6 | 1.77377 / 47.17 | element 6 |
| 12 | -16.683 | d12 | air | asphere |
| 13 | infinity | 0.8 | 1.5168 / 64.20 | prism, filter or cover glass |
| 14 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.8783E-04 | 8.6286E-06 | -1.30672E-07 | 7.55737E-10 |
| 2 | -0.8663 | 6.1157E-05 | 1.09422E-05 | 1.46163E-07 | -1.54219E-09 |
| 5 | -1.6021 | -5.73907E-05 | -4.01781E-05 | 3.53686E-06 | -2.92845E-07 |
| 6 | 0 | 2.471E-04 | -2.64053E-05 | 4.45908E-06 | -3.24964E-07 |
| 12 | 0 | 2.38895E-04 | -6.49482E-06 | 2.94399E-07 | -6.11437E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7 | mm | 0.0425 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 11.33 | mm | 0.0453 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7 | mm | 0.0137 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 19.47 | mm | 0.0779 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7 | mm | 0.0147 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints the index 1.15168 for the filter. This is a misprint of 1.5168, the glass with
  the Abbe number 64.20. Only so does the image lie at the printed 0.7 mm.
