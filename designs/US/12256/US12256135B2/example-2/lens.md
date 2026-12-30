# Camera lens, 7 elements, 17.2 mm, f/2.06

- lens: US12256135B2/example-2
- source: US12256135B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.2
- f_number: 2.06
- half_field_deg: 24.65
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 7 elements and 6 aspheric surfaces. The focal length is 17.2 mm at f/2.06,
with a half field of 24.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.535 | 1.78 | 1.72916 / 54.7 | element 1 |
| 2 | 54.576 | 1.59 | air |  |
| 3 | 1116.973 | 0.5 | 1.76182 / 26.5 | element 2 |
| 4 | 15.804 | 1.18 | air |  |
| 5 | infinity | 1 | air | stop |
| 6 | -16.891 | 0.5 | 1.6398 / 34.5 | element 3 |
| 7 | 5.764 | 2.04 | 1.90043 / 37.4 | element 4 |
| 8 | -19.006 | 0.33 | air |  |
| 9 | 9.018 | 0.55 | 1.6155 / 25.8 | element 5, asphere |
| 10 | 6.674 | 2.94 | air | asphere |
| 11 | -4.712 | 1.8 | 1.6707 / 19.3 | element 6, asphere |
| 12 | -6.144 | 0.16 | air | asphere |
| 13 | 8.031 | 1.93 | 1.5311 / 56 | element 7, asphere |
| 14 | 10.796 | 5.219045 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 9 | 0 | -1.84389E-03 | -1.16302E-04 | 4.41572E-06 | 1.25231E-07 | -7.95831E-09 | 0 |
| 10 | 0 | -1.02522E-03 | -1.31968E-04 | 8.52375E-06 | -9.50218E-08 | -2.02084E-09 | 0 |
| 11 | 0 | 5.16315E-03 | -3.54315E-04 | 2.68121E-05 | -1.19044E-06 | 2.36728E-08 | 0 |
| 12 | 0 | 1.70854E-03 | -8.20838E-05 | 4.87853E-06 | -1.77527E-07 | 2.49283E-09 | 0 |
| 13 | -9.97557 | -1.35719E-03 | 1.42774E-05 | 8.1911E-07 | -4.84714E-08 | 9.59127E-10 | -6.48919E-12 |
| 14 | -20.8501 | -9.41503E-04 | -1.72682E-05 | 1.41035E-06 | -4.48295E-08 | 6.50318E-10 | -3.78611E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.2 | mm | 0.0688 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 5.22 | mm | 0.0209 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
