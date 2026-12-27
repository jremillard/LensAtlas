# Zoom lens, 17 elements, 40.81 to 147 mm, f/2.88

- lens: US9459433B2/example-1
- source: US9459433B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 40.81 to 147
- f_number: 2.88
- half_field_deg: 15.14 to 4.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and zoom lens apparatus using the
same". It has 17 elements and 4 aspheric surfaces. The focal length is 40.81 to 147 mm at f/2.88,
with a half field of 15.14 to 4.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d21 | d24 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 40.81 | 2.88 | 15.145 | 2.37405 | 53.60336 | 2.66 | 17.40204 | 2.75105 |
| 2 | 77.27 | 2.88 | 7.925 | 30.19289 | 25.78456 | 4.51221 | 14.96669 | 3.33413 |
| 3 | 147 | 2.88 | 4.15 | 54.03064 | 1.94673 | 3.35411 | 16.40901 | 3.05003 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.3375 | 2.6 | 1.7552 / 27.51 | element 1 |
| 2 | 82.5673 | 7.84 | 1.497 / 81.61 | element 2 |
| 3 | -416.6091 | 0.15 | air |  |
| 4 | 90.726 | 5.49 | 1.43875 / 94.93 | element 3 |
| 5 | 505.9141 | d5 | air |  |
| 6 | -508.8493 | 3.09 | 1.84666 / 23.78 | element 4 |
| 7 | -91.3157 | 0.15 | air |  |
| 8 | -494.7262 | 1.6 | 1.497 / 81.61 | element 5 |
| 9 | 30.3801 | 2.57 | 1.84666 / 23.78 | element 6 |
| 10 | 34.4288 | 5.76 | air |  |
| 11 | -37.0156 | 1.5 | 1.804 / 46.57 | element 7 |
| 12 | -1277.2503 | d12 | air |  |
| 13 | infinity | 1.7 | air | stop |
| 14 | 37.4087 | 5.49 | 1.497 / 81.61 | element 8, asphere |
| 15 | -95.1515 | 5.79 | air | asphere |
| 16 | 62.6888 | 1.5 | 1.76182 / 26.52 | element 9 |
| 17 | 33.5342 | 7.08 | 1.497 / 81.61 | element 10 |
| 18 | -35.3755 | 0.15 | air |  |
| 19 | 170.5876 | 3.08 | 1.59282 / 68.63 | element 11 |
| 20 | -69.197 | 1.3 | 1.64769 / 33.79 | element 12 |
| 21 | -143.004 | d21 | air |  |
| 22 | infinity | 1.74 | 1.92286 / 18.9 | element 13 |
| 23 | -79.8304 | 1 | 1.7432 / 49.29 | element 14 |
| 24 | 20.8 | d24 | air | asphere |
| 25 | -220.9532 | 1.2 | 1.5927 / 35.31 | element 15 |
| 26 | 31.1472 | d26 | air |  |
| 27 | 31.3625 | 9.59 | 1.8061 / 40.88 | element 16, asphere |
| 28 | -24 | 1.5 | 1.64769 / 33.79 | element 17 |
| 29 | infinity | 22.8 | air |  |
| 30 | infinity | 4 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 0 | -2.0856E-06 | 7.5646E-09 | 8.5023E-11 | -3.0217E-13 |
| 15 | 0 | 1.4855E-05 | 9.4303E-09 | 1.045E-10 | -3.4344E-13 |
| 24 | -0.6116 | 3.8316E-06 | 9.5787E-09 | -2.1039E-11 | 0 |
| 27 | -0.0172 | -3.6348E-06 | -4.7277E-09 | 1.3666E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 40.81 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 26.24 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 15.145 deg, position 1 | 10.82 | mm | 0.216 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 77.27 | mm | 0.309 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 26.24 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 26.24 | mm | 0.105 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf_1`
  (calculated 27.1485), `bf_2` (calculated 27.1487), `bf_3` (calculated 27.1485). The patent means
  something else, or the number was misread.
