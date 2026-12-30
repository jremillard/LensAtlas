# Camera lens, 7 elements, 17.4 mm, f/2.89

- lens: US8390943B2/example-4
- source: US8390943B2
- example: Example 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 17.4
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 4 aspheric surfaces. The focal length is 17.4 mm at
f/2.89.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.84 | 0.56 | 1.48749 / 70.23 | element 1 |
| 2 | 7.43 | 1.88 | air |  |
| 3 | 18.522 | 2.1 | 1.834 / 37.16 | element 2 |
| 4 | -22.398 | 0.86 | 1.56732 / 53 | element 3 |
| 5 | 22.062 | 1.84 | air |  |
| 6 | infinity | 3.9 | air | stop |
| 7 | -12.226 | 1.64 | 1.75265 / 26.5 | element 4 |
| 8 | 20.027 | 5.42 | 1.72669 / 54.7 | element 5 |
| 9 | -11.18 | 0.15 | air |  |
| 10 | 37.205 | 2.23 | 1.7432 / 49.34 | element 6, asphere |
| 11 | -38.408 | 1.8 | air | asphere |
| 12 | -82 | 1 | 1.53071 / 55.67 | element 7, asphere |
| 13 | 168 | 14.86 | air | asphere |
| 14 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 15 | infinity | 2.04 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -8.323 | 1.43803E-05 | 2.70208E-08 | -1.15996E-09 |
| 11 | 9.024 | 3.74844E-05 | -5.71708E-10 | -4.43968E-11 |
| 12 | -2.677 | 1.02373E-05 | -6.51161E-08 | 4.34427E-10 |
| 13 | -1.407 | 7.77734E-07 | 7.60175E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 17.4 | mm | 0.0696 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
