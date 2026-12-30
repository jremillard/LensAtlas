# Zoom lens, 14 elements, 17.66 to 135.81 mm, f/1.85 to 3.91

- lens: US9952446B2/example-5
- source: US9952446B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 17.66 to 135.81
- f_number: 1.85 to 3.91
- half_field_deg: 9.64 to 1.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 14 elements and 2 aspheric surfaces. The focal length is 17.66 to 135.81
mm at f/1.85 to 3.91, with a half field of 9.64 to 1.27 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 3.66 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d12 | d20 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 17.66 | 1.85 | 9.64 | 3.91 | 16.03 | 3.79 | 4.76 |
| 2 | 53.84 | 2.85 | 3.19 | 13.52 | 6.42 | 7.18 | 1.38 |
| 3 | 135.81 | 3.91 | 1.27 | 18.47 | 1.47 | 0.98 | 7.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.003 | 5.25 | 1.497 / 81.5 | element 1 |
| 2 | 2003.993 | 0.15 | air |  |
| 3 | 29.6 | 5.06 | 1.497 / 81.5 | element 2 |
| 4 | 133.97 | 7.32 | air |  |
| 5 | 26.212 | 4.32 | 1.48749 / 70.2 | element 3 |
| 6 | -145.479 | 1 | 1.90366 / 31.3 | element 4 |
| 7 | 29.218 | d7 | air |  |
| 8 | 25.86 | 0.6 | 2.001 / 29.1 | element 5 |
| 9 | 7.797 | 3.39 | air |  |
| 10 | -8.273 | 0.5 | 1.6968 / 55.5 | element 6 |
| 11 | 14.965 | 1.17 | 1.95906 / 17.5 | element 7 |
| 12 | -74.06 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 11.195 | 5.08 | 1.58313 / 59.4 | element 8, asphere |
| 15 | -26.126 | 1.26 | air | asphere |
| 16 | 18.549 | 0.6 | 2.00069 / 25.5 | element 9 |
| 17 | 8.162 | 4.2 | 1.48749 / 70.2 | element 10 |
| 18 | 105.025 | 0.14 | air |  |
| 19 | 29.533 | 2.19 | 1.48749 / 70.2 | element 11 |
| 20 | -22.733 | d20 | air |  |
| 21 | 97.689 | 1.6 | 1.95906 / 17.5 | element 12 |
| 22 | -13.404 | 0.5 | 2.001 / 29.1 | element 13 |
| 23 | 11.21 | d23 | air |  |
| 24 | 10.88 | 1.69 | 1.60342 / 38 | element 14 |
| 25 | 304.611 | 2.02 | air |  |
| 26 | infinity | 2.34 | 1.51633 / 64.1 |  |
| 27 | infinity | 3.31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | -0.323085 | -7.60166E-05 | 2.46678E-07 | -4.90244E-10 |
| 15 | -0.956626 | 9.23051E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 17.66 | mm | 0.0706 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 6.87 | mm | 0.0275 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 53.84 | mm | 0.215 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 6.87 | mm | 0.0275 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 135.81 | mm | 0.543 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 6.87 | mm | 0.0679 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
