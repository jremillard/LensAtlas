# Zoom lens, 5 elements, 39.19 mm, f/4

- lens: US5434711A/example-8
- source: US5434711A
- example: Example 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 39.19
- f_number: 4
- half_field_deg: 29.4
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 5
elements and 6 aspheric surfaces. The focal length is 39.19 mm at f/4, with a half field of 29.4
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -119.743 | 1.5 | 1.58547 / 29.9 | element 1, asphere |
| 2 | 86.164 | 2.4 | air | asphere |
| 3 | 14.695 | 4.27 | 1.48749 / 70.2 | element 2 |
| 4 | 165.302 | 4.02 | air |  |
| 5 | -19.702 | 1.5 | 1.744 / 44.8 | element 3, asphere |
| 6 | 485.91 | 5.4 | 1.56883 / 56.3 | element 4 |
| 7 | -9.399 | 14.08 | air | asphere |
| 8 | -11.193 | 1.5 | 1.72916 / 54.7 | element 5, asphere |
| 9 | -53.182 | 12.623077 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.16051E-06 | -2.76735E-08 | 6.20461E-10 |
| 2 | 0 | 1.51644E-05 | -3.1647E-08 | 9.0435E-10 |
| 5 | 0 | -2.37346E-04 | -1.96777E-06 | -4.43798E-08 |
| 7 | 0 | -5.351E-06 | -5.1536E-08 | 4.84101E-09 |
| 8 | 0 | 7.03969E-05 | 1.37935E-06 | -3.92132E-09 |
| 9 | 0 | -2.51051E-06 | 2.90215E-07 | -1.64928E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 39.19 | mm | 0.157 | printed | lens table of Example 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 12.62 | mm | 0.0505 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 4, 7 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
