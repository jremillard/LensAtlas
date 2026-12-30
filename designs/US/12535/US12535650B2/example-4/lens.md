# Camera lens, 7 elements, 33.08 mm, f/1.85

- lens: US12535650B2/example-4
- source: US12535650B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 33.08
- f_number: 1.85
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 8 aspheric surfaces. The focal length is 33.08 mm at f/1.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 6 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.12 | 1.5 | 1.72825 / 28.5 | element 1 |
| 2 | 12.036 | 4.92 | 1.804 / 46.5 | element 2 |
| 3 | 39.963 | 1.12 | air |  |
| 4 | 11.035 | 1.33 | 1.6804 / 18.1 | element 3, asphere |
| 5 | 7.194 | 3.74 | air | asphere |
| 6 | infinity | 3.55 | air | stop |
| 7 | -22.824 | 1.45 | 1.804 / 46.5 | element 4 |
| 8 | -18.868 | 0.84 | air |  |
| 9 | -23.27 | 3.35 | 1.6804 / 18.1 | element 5, asphere |
| 10 | -47.108 | 1 | air | asphere |
| 11 | -9.509 | 3.17 | 1.5311 / 56 | element 6, asphere |
| 12 | -8.011 | 0.2 | air | asphere |
| 13 | 11.951 | 2.92 | 1.6155 / 25.8 | element 7, asphere |
| 14 | 12.696 | 11.887229 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -2.6885 | -1.04742E-04 | 5.62415E-07 | -4.65789E-08 | 2.52007E-09 | -5.22231E-11 | 3.79457E-13 |
| 5 | 0 | -4.81826E-04 | -2.05447E-06 | -4.94086E-08 | 1.93962E-09 | -6.95594E-11 | 0 |
| 9 | 0 | -4.5534E-04 | -4.28696E-06 | 3.05739E-08 | -4.04397E-09 | 3.30442E-11 | 0 |
| 10 | 0 | -4.30569E-04 | 3.47076E-06 | -7.9364E-08 | 1.63383E-09 | -1.90372E-11 | 7.68428E-14 |
| 11 | 0 | 5.25524E-04 | -7.46425E-06 | 3.18527E-07 | -4.06261E-09 | 1.74226E-11 | 2.64968E-14 |
| 12 | -0.776547 | 1.31469E-04 | 1.25454E-06 | -2.88332E-08 | 7.18099E-10 | -5.93048E-12 | 1.52782E-14 |
| 13 | 0 | -5.76433E-04 | 8.17828E-06 | -1.15678E-07 | 9.44995E-10 | -4.20503E-12 | 5.71111E-15 |
| 14 | 0 | -6.4462E-04 | 9.84059E-06 | -1.34057E-07 | 1.11603E-09 | -5.29814E-12 | 9.97952E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 33.08 | mm | 0.132 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 11.91 | mm | 0.0476 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
