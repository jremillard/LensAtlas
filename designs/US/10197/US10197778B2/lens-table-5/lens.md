# Zoom lens, 11 elements, 4.77 to 18.81 mm, f/1.86 to 4.28

- lens: US10197778B2/lens-table-5
- source: US10197778B2
- example: Lens table 5, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.77 to 18.81
- f_number: 1.86 to 4.28
- half_field_deg: 49.04 to 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.77 to 18.81
mm at f/1.86 to 4.28, with a half field of 49.04 to 16.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.77 | 1.86 | 49.04 | 13.4 | 9.22 | 11.48 |
| 2 | 9.09 | 2.89 | 31.19 | 12.35 | 2.11 | 19.64 |
| 3 | 18.81 | 4.28 | 16.3 | 1.59 | 0.63 | 31.89 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.756 | 1.7 | 1.6968 / 55.5 | element 1 |
| 2 | 15.125 | 6.94 | air |  |
| 3 | 40.147 | 1.3 | 1.6968 / 55.5 | element 2 |
| 4 | 14.976 | 5.15 | air |  |
| 5 | -505.394 | 0.9 | 1.59522 / 67.7 | element 3 |
| 6 | 25.274 | 0.99 | air |  |
| 7 | 20.849 | 1.44 | 1.95906 / 17.5 | element 4 |
| 8 | 36.871 | d8 | air |  |
| 9 | -13.931 | 1 | 1.89286 / 20.4 | element 5 |
| 10 | -12.807 | 0.45 | 1.6968 / 55.5 | element 6 |
| 11 | -150.001 | d11 | air |  |
| 12 | infinity | 0.1 | air | stop |
| 13 | 9.866 | 2.73 | 1.58313 / 59.4 | element 7, asphere |
| 14 | 70.012 | 0.52 | air | asphere |
| 15 | 10.411 | 2.87 | 1.497 / 81.5 | element 8 |
| 16 | -118.079 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 13.626 | 2.03 | air |  |
| 18 | 8.67 | 3.36 | 1.4971 / 81.6 | element 10, asphere |
| 19 | -62.272 | d19 | air | asphere |
| 20 | -8.755 | 0.6 | 1.85478 / 24.8 | element 11 |
| 21 | -10.75 | 0.68 | air |  |
| 22 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -4.71946E-05 | -5.9491E-07 | 3.15429E-09 | -2.94864E-10 |
| 14 | 0 | -1.40642E-05 | 6.52379E-07 | -4.60192E-08 | 3.18797E-10 |
| 18 | 0 | -3.07501E-04 | 5.74877E-07 | -3.64648E-08 | -6.56242E-09 |
| 19 | 0 | 3.37333E-04 | 3.5279E-06 | -1.00775E-07 | -5.00773E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.77 | mm | 0.0191 | printed | lens table of Lens table 5 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 2.69 | mm | 0.0108 | printed | lens table of Lens table 5 in text.md |
| f_2 | focal length | position 2 | 9.09 | mm | 0.0364 | printed | lens table of Lens table 5 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 2.69 | mm | 0.0108 | printed | lens table of Lens table 5 in text.md |
| f_3 | focal length | position 3 | 18.81 | mm | 0.0752 | printed | lens table of Lens table 5 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 2.69 | mm | 0.0108 | printed | lens table of Lens table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 2.67315). The
  patent means something else, or the number was misread.
