# Camera lens, 7 elements, 16.16 mm, f/2.89

- lens: US8390943B2/example-2
- source: US8390943B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.16
- f_number: 2.89
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Corporation from the patent "Optical system, and imaging apparatus
incorporating the same". It has 7 elements and 2 aspheric surfaces. The focal length is 16.16 mm at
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
| 1 | 37.763 | 1 | 1.48749 / 70.23 | element 1 |
| 2 | 8.553 | 2.61 | air |  |
| 3 | 22.373 | 2.46 | 1.834 / 37.16 | element 2 |
| 4 | -21.797 | 0.69 | 1.56732 / 42.82 | element 3 |
| 5 | 54.431 | 1.84 | air |  |
| 6 | infinity | 4.17 | air | stop |
| 7 | -9.862 | 0.8 | 1.75211 / 25.05 | element 4 |
| 8 | 102.176 | 5.01 | 1.72916 / 54.68 | element 5 |
| 9 | -10.386 | 0.13 | air |  |
| 10 | 22.942 | 2.8 | 1.53071 / 55.67 | element 6, asphere |
| 11 | -27.438 | 0.31 | air | asphere |
| 12 | -84.633 | 1 | 1.84666 / 23.78 | element 7 |
| 13 | -228.457 | 15.5 | air |  |
| 14 | infinity | 4.05 | 1.51633 / 64.14 |  |
| 15 | infinity | 2.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | -0.099 | -4.1449E-05 | 1.50625E-07 | -6.63952E-10 |
| 11 | 0.004 | 1.58636E-05 | 1.46862E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.16 | mm | 0.0646 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 11, 13 of the patent is variable. The lens is given at one setting only,
  the first that the patent prints.
