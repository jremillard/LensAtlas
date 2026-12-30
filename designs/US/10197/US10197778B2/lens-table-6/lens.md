# Zoom lens, 12 elements, 4.55 to 26.82 mm, f/1.82 to 5.05

- lens: US10197778B2/lens-table-6
- source: US10197778B2
- example: Lens table 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 26.82
- f_number: 1.82 to 5.05
- half_field_deg: 50.4 to 11.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus
including the same". It has 12 elements and 4 aspheric surfaces. The focal length is 4.55 to 26.82
mm at f/1.82 to 5.05, with a half field of 50.4 to 11.59 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d8 | d11 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 1.82 | 50.4 | 15.34 | 17.64 | 4.08 | 2.84 | 0.61 |
| 2 | 11.6 | 3.14 | 25.37 | 20.43 | 1.25 | 3.95 | 2.32 | 12.56 |
| 3 | 26.82 | 5.05 | 11.59 | 3.53 | 1.2 | 3.77 | 1.55 | 30.48 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.184 | 1.7 | 1.6968 / 55.5 | element 1 |
| 2 | 24.232 | 3.3 | air |  |
| 3 | 27.212 | 1.3 | 1.6968 / 55.5 | element 2 |
| 4 | 15.792 | 9.55 | air |  |
| 5 | -509.58 | 0.9 | 1.59522 / 67.7 | element 3 |
| 6 | 25.972 | 3.97 | air |  |
| 7 | 19.772 | 1.53 | 1.95906 / 17.5 | element 4 |
| 8 | 26.298 | d8 | air |  |
| 9 | -14.945 | 1 | 1.89286 / 20.4 | element 5 |
| 10 | -13.068 | 0.45 | 1.6968 / 55.5 | element 6 |
| 11 | -35.965 | d11 | air |  |
| 12 | infinity | 0.31 | air | stop |
| 13 | 10.59 | 4.4 | 1.58313 / 59.4 | element 7, asphere |
| 14 | -63.791 | 0.64 | air | asphere |
| 15 | 13.792 | 4.02 | 1.497 / 81.5 | element 8 |
| 16 | -15.737 | 0.45 | 1.90366 / 31.3 | element 9 |
| 17 | 15.45 | 1.3 | air |  |
| 18 | 9.506 | 5.36 | 1.4971 / 81.6 | element 10, asphere |
| 19 | 60.521 | d19 | air | asphere |
| 20 | 36.387 | 1 | 1.95906 / 17.5 | element 11 |
| 21 | 497.918 | d21 | air |  |
| 22 | -14.552 | 0.6 | 1.7495 / 35.3 | element 12 |
| 23 | -58.27 | d23 | air |  |
| 24 | infinity | 2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.56184E-05 | 3.77001E-07 | -4.93177E-09 | -6.61398E-11 |
| 14 | 0 | 7.28817E-06 | 1.02043E-06 | -2.06961E-08 | 7.28757E-11 |
| 18 | 0 | -1.78046E-04 | 2.77005E-07 | -9.53773E-08 | -1.70793E-09 |
| 19 | 0 | 2.67227E-04 | 5.8856E-06 | -3.01472E-07 | 1.98075E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | lens table of Lens table 6 in text.md |
| bf_1 | paraxial focus from the last surface with power | position 1 | 2.62 | mm | 0.0105 | printed | lens table of Lens table 6 in text.md |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | lens table of Lens table 6 in text.md |
| bf_2 | paraxial focus from the last surface with power | position 2 | 14.56 | mm | 0.0582 | printed | lens table of Lens table 6 in text.md |
| f_3 | focal length | position 3 | 26.82 | mm | 0.107 | printed | lens table of Lens table 6 in text.md |
| bf_3 | paraxial focus from the last surface with power | position 3 | 32.48 | mm | 0.13 | printed | lens table of Lens table 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
