# Zoom lens, 10 elements, 5.13 to 49 mm, f/3.46 to 6.08

- lens: US8873169B2/embodiment-2
- source: US8873169B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.13 to 49
- f_number: 3.46 to 6.08
- half_field_deg: 37.25 to 4.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus using
the same". It has 10 elements and 6 aspheric surfaces. The focal length is 5.13 to 49 mm at f/3.46
to 6.08, with a half field of 37.25 to 4.42 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d7 | d14 | d16 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.13 | 3.46 | 37.25 | 0.98 | 17.25 | 1 | 1 | 5.95 |
| 2 | 14.13 | 4.59 | 15.54 | 9.4 | 6.4 | 3.89 | 3.23 | 6.78 |
| 3 | 49 | 6.08 | 4.42 | 21.09 | 1.01 | 5.6 | 11.25 | 2.12 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.196 | 0.8 | 1.95906 / 17.5 | element 1 |
| 2 | 16.67 | 3.8 | 1.497 / 81.5 | element 2 |
| 3 | -153.334 | d3 | air | asphere |
| 4 | -86.714 | 0.7 | 2 / 35 | element 3, asphere |
| 5 | 5.055 | 2.5 | air | asphere |
| 6 | 10.374 | 1.2 | 1.95906 / 17.5 | element 4 |
| 7 | 24.936 | d7 | air |  |
| 8 | 6.76 | 1.3 | 1.58313 / 59.4 | element 5, asphere |
| 9 | -28.022 | 0.92 | air | asphere |
| 10 | infinity | 1.48 | air | stop |
| 11 | 12.833 | 0.5 | 1.92286 / 18.9 | element 6 |
| 12 | 6.622 | 0.59 | air |  |
| 13 | -15.354 | 1.3 | 1.60311 / 60.6 | element 7 |
| 14 | -6.671 | d14 | air |  |
| 15 | -17.789 | 0.5 | 1.48749 / 70.2 | element 8 |
| 16 | 35.611 | d16 | air |  |
| 17 | 10.299 | 2 | 1.6968 / 55.5 | element 9, asphere |
| 18 | -343.76 | 0.6 | 1.95906 / 17.5 | element 10 |
| 19 | 43.475 | d19 | air |  |
| 20 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 21 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -731.962 | -1.14926E-05 | 2.33213E-07 | -2.00137E-09 | 7.71487E-12 |
| 4 | 99.8388 | -2.44978E-05 | -9.36072E-06 | 4.56818E-07 | -5.66208E-09 |
| 5 | -0.729895 | 2.81012E-05 | -1.52919E-05 | 2.94629E-07 | 1.40575E-08 |
| 8 | -1.45251 | 1.1032E-03 | 7.89281E-05 | 4.45072E-06 | 1.51504E-06 |
| 9 | 15.4426 | 1.54338E-03 | 1.03118E-04 | 1.01919E-06 | 2.61339E-06 |
| 17 | 0.0336016 | -2.80855E-05 | 5.01565E-06 | -2.92177E-07 | 5.9186E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.13 | mm | 0.0205 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 7.38 | mm | 0.0295 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.25 deg, position 1 | 3.33 | mm | 0.0666 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 14.13 | mm | 0.0565 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 8.21 | mm | 0.0328 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.55 | mm | 0.0245 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
