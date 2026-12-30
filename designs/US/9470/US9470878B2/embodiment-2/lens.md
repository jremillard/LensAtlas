# Zoom lens, 11 elements, 4.6 to 98 mm, f/3.23 to 7.1

- lens: US9470878B2/embodiment-2
- source: US9470878B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.6 to 98
- f_number: 3.23 to 7.1
- half_field_deg: 35.61 to 2.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus using
the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.6 to 98 mm at f/3.23 to
7.1, with a half field of 35.61 to 2.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.025 behind surface 3, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 4.6 | 3.23 | 35.61 | 0.93 | 16.88 | 8.71 | 2.05 |
| 2 | 18.41 | 4.03 | 11.89 | 13.67 | 5.02 | 5.88 | 9.79 |
| 3 | 98 | 7.1 | 2.22 | 22.36 | 0.43 | 26.42 | 0.5 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.461 | 0.82 | 1.85478 / 24.8 | element 1 |
| 2 | 22.944 | 3.6 | 1.497 / 81.5 | element 2 |
| 3 | 254.593 | 0.05 | air |  |
| 4 | 23.445 | 2.9 | 1.7725 / 49.6 | element 3 |
| 5 | 90.522 | d5 | air |  |
| 6 | 419.262 | 0.4 | 1.85135 / 40.1 | element 4, asphere |
| 7 | 5.82 | 2.9 | air | asphere |
| 8 | -17.299 | 0.3 | 1.804 / 46.6 | element 5 |
| 9 | 17.299 | 0.17 | air |  |
| 10 | 11.783 | 1.4 | 1.95906 / 17.5 | element 6 |
| 11 | 84.857 | d11 | air |  |
| 12 | infinity | -0.2 | air | stop |
| 13 | 6.536 | 1.6 | 1.76802 / 49.2 | element 7, asphere |
| 14 | -29.454 | 0.05 | air | asphere |
| 15 | 6.013 | 1.4 | 1.713 / 53.9 | element 8 |
| 16 | 15.587 | 0.3 | 2.00069 / 25.5 | element 9 |
| 17 | 4.008 | d17 | air |  |
| 18 | 11.73 | 2.35 | 1.63854 / 55.4 | element 10 |
| 19 | -13.615 | 0.4 | 1.85026 / 32.3 | element 11 |
| 20 | -76.48 | d20 | air |  |
| 21 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 22 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 5342.63 | -2.0648E-05 | 5.25368E-07 | 6.34498E-08 | -2.15677E-09 |
| 7 | 0.0417379 | -2.64028E-05 | 1.12311E-05 | 1.28046E-07 | 6.42672E-09 |
| 13 | -0.417957 | -2.59838E-04 | 2.92481E-05 | -4.08923E-07 | 1.14646E-08 |
| 14 | -2.80658 | 1.00177E-04 | 4.3757E-05 | -1.42559E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.6 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.62 | mm | 0.0105 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 18.41 | mm | 0.0736 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 10.36 | mm | 0.0414 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 98 | mm | 0.392 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 1.07 | mm | 0.049 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 1.01586). The
  patent means something else, or the number was misread.
