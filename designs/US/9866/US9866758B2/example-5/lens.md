# Zoom lens, 15 elements, 3.45 to 12.27 mm, f/3.5 to 4.5

- lens: US9866758B2/example-5
- source: US9866758B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 3.45 to 12.27
- f_number: 3.5 to 4.5
- half_field_deg: 41.94 to 17.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus
including the same". It has 15 elements and 4 aspheric surfaces. The focal length is 3.45 to 12.27
mm at f/3.5 to 4.5, with a half field of 41.94 to 17.53 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d15 | d16 | d23 | d25 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 3.45 | 3.5 | 41.94 | 0.75 | 27.97 | 17.97 | 2.77 | 5.89 | 6.72 |
| 2 | 12.27 | 4.5 | 17.53 | 7.67 | 7.88 | 6.01 | 6.24 | 13.48 | 16.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 101.121 | 1.45 | 1.83481 / 42.7 | element 1 |
| 2 | 54.11 | 6.95 | 1.43875 / 94.9 | element 2 |
| 3 | -196.564 | 0.05 | air |  |
| 4 | 46.649 | 4.9 | 1.43875 / 94.9 | element 3 |
| 5 | 180.155 | d5 | air |  |
| 6 | -605.164 | 0.75 | 1.883 / 40.8 | element 4 |
| 7 | 10.219 | 1.78 | air |  |
| 8 | 63.545 | 0.6 | 1.85135 / 40.1 | element 5, asphere |
| 9 | 17.813 | 1.76 | air | asphere |
| 10 | 32.23 | 0.6 | 1.7725 / 49.6 | element 6 |
| 11 | 16.287 | 1.79 | air |  |
| 12 | -69.142 | 0.3 | 2.001 / 29.1 | element 7 |
| 13 | 43.567 | 0.1 | air |  |
| 14 | 18.759 | 2.1 | 1.95906 / 17.5 | element 8 |
| 15 | -194.297 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 10.237 | 3.85 | 1.55332 / 71.7 | element 9, asphere |
| 18 | -44.683 | 0.23 | air | asphere |
| 19 | 26.181 | 0.6 | 1.804 / 46.6 | element 10 |
| 20 | 11.064 | 0.33 | air |  |
| 21 | 12.699 | 0.6 | 2.001 / 29.1 | element 11 |
| 22 | 8.945 | 4.2 | 1.497 / 81.5 | element 12 |
| 23 | -40.315 | d23 | air |  |
| 24 | 32.816 | 0.7 | 1.48749 / 70.2 | element 13 |
| 25 | 12.338 | d25 | air |  |
| 26 | 20.674 | 2.5 | 1.883 / 40.8 | element 14 |
| 27 | -23.568 | 0.5 | 2.00069 / 25.5 | element 15 |
| 28 | 145.228 | d28 | air |  |
| 29 | infinity | 0.8 | 1.51633 / 64.1 |  |
| 30 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 2.02182E-04 | 2.53327E-06 | -2.62556E-10 |
| 9 | 0 | 2.4163E-04 | 1.89978E-06 | 5.12985E-08 |
| 17 | -0.87483 | -1.17633E-05 | 1.36705E-06 | -2.63087E-09 |
| 18 | 0 | 2.51294E-05 | 1.75696E-06 | -1.2507E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.45 | mm | 0.0138 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 8.25 | mm | 0.033 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 12.27 | mm | 0.0491 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 17.71 | mm | 0.0708 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent also prints a third position with a focal length of 350 mm at F/8. With the printed,
  rounded spaces it comes out at 343.5 mm, and the image is 1 mm behind the printed plane. It is
  left out.
