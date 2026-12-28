# Camera lens, 11 elements, 16.423 mm, f/1.85

- lens: US9791665B2/example-2
- source: US9791665B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.423
- f_number: 1.85
- half_field_deg: 41.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
11 elements and 3 aspheric surfaces. The focal length is 16.423 mm at f/1.85, with a half field of
41.4 degrees.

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
- Half field: 41.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.799 | 1.323 | 1.59282 / 68.62 | element 1 |
| 2 | 15.61105 | 3.416 | air |  |
| 3 | 20.393 | 1.3 | 1.48749 / 70.4 | element 2 |
| 4 | 12.27578 | 4.263 | air | asphere |
| 5 | 28.64975 | 1.3 | 1.59282 / 68.62 | element 3 |
| 6 | 17.25869 | 12.261 | air |  |
| 7 | 24.54423 | 2.671 | 1.7555 / 25.07 | element 4 |
| 8 | 67.15651 | 2.731 | air |  |
| 9 | 45.44696 | 5.149 | 1.51118 / 51.02 | element 5 |
| 10 | -17.58491 | 1.3 | 1.72151 / 29.24 | element 6 |
| 11 | -26.1972 | 4.537 | air |  |
| 12 | infinity | 2.622 | air | stop |
| 13 | -22.57627 | 1.3 | 1.844 / 24.8 | element 7, asphere |
| 14 | 40.50564 | 2.002 | air |  |
| 15 | 46.91423 | 3.799 | 1.55332 / 71.68 | element 8 |
| 16 | -35.24937 | 0.15 | air |  |
| 17 | 60.91254 | 4.484 | 1.59282 / 68.62 | element 9 |
| 18 | -24.43053 | 0.15 | air |  |
| 19 | 2571.1942 | 2.579 | 1.67 / 51.63 | element 10 |
| 20 | -40.12451 | 1 | air | asphere |
| 21 | 30.9466 | 1.3 | 1.49831 / 65.13 | element 11 |
| 22 | 15.86706 | 22.363 | air |  |
| 23 | infinity | 2.5 | 1.5168 / 64.2 |  |
| 24 | infinity | 2.977 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -3.4017685E-05 | -5.3255848E-07 | 1.6413159E-08 | -5.0887809E-10 | 8.366306E-12 | -8.0975816E-14 | 4.2913217E-16 |
| 13 | 0 | -5.0368411E-05 | 4.3623153E-08 | -9.7382105E-10 | 3.7464172E-12 | 0 | 0 | 0 |
| 20 | 0 | 1.9111821E-05 | -7.296068E-08 | 2.5253312E-09 | -2.5561932E-11 | 5.3347742E-14 | 8.5054372E-16 | -4.6063377E-19 |

| surface | A18 | A20 |
|---|---|---|
| 4 | -1.0579084E-18 | 5.0318999E-22 |
| 13 | 0 | 0 |
| 20 | -5.330359E-20 | 1.9371533E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.423 | mm | 0.0657 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 26.989 | mm | 0.108 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
