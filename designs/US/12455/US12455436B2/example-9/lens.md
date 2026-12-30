# Wide-angle lens, 4 elements, 0.241 mm, f/2.89

- lens: US12455436B2/example-9
- source: US12455436B2
- example: Example 9, in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.241
- f_number: 2.89
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 4 elements and 4 aspheric surfaces. The focal length is 0.241 mm at f/2.89, with
a half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.1789 | 0.066 | 1.63048 / 23 | element 1, asphere |
| 2 | infinity | 0.1 | 2.1042 / 17 |  |
| 3 | infinity | 0.045 | 1.52 / 50 | element 2 |
| 4 | 0.1309 | 0.102 | air | asphere |
| 5 | infinity | 0 | 1.59 / 31 |  |
| 6 | infinity | 0 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.1 | 2.1042 / 17 |  |
| 8 | infinity | 0.109 | 1.52 / 50 | element 3 |
| 9 | -0.1437 | 0.03 | air | asphere |
| 10 | infinity | 0 | 1.5101 / 57.5 |  |
| 11 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 12 | infinity | 0.065 | 1.52 / 50 | element 4 |
| 13 | -0.6293 | 0.03 | air | asphere |
| 14 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.024549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -895953 | 8.97834E+00 | 6.88544E+01 | -3.52764E+03 | 4.12939E+04 | -1.68946E+05 |
| 4 | -30.009 | 8.93183E+02 | -1.94671E+05 | 3.87327E+07 | -4.00219E+09 | 1.76454E+11 |
| 9 | -0.083468 | 1.54201E+01 | 5.18477E+03 | -7.15389E+05 | 4.99928E+07 | -8.06671E+08 |
| 13 | -1093.23 | -7.61975E+01 | 7.21542E+03 | -4.29188E+05 | 1.28397E+07 | -1.49959E+08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.241 | mm | 0.006 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The printed back focus of 0.024 mm holds for the object at 10 mm; calculated: 0.024549 mm. It is not in
  the table above, because the focus for an object at infinity is another one.
