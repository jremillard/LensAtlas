# Zoom lens, 10 elements, 2.66 to 91.98 mm, f/2.06 to 5.25

- lens: US7420746B2/example-1
- source: US7420746B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.66 to 91.98
- f_number: 2.06 to 5.25
- half_field_deg: 28.9 to 0.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
having the same". It has 10 elements and 2 aspheric surfaces. The focal length is 2.66 to 91.98
mm at f/2.06 to 5.25, with a half field of 28.9 to 0.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.66 | 2.06 | 28.9 | 0.65 | 23.14 | 7.68 | 5.97 | 1.26458 |
| 2 | 15.08 | not given | not given | 15.94 | 7.85 | 3.62 | 10.04 | 1.262368 |
| 3 | 91.98 | 5.25 | 0.9 | 22.49 | 1.3 | 11.45 | 2.21 | 1.263142 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.258 | 1.05 | 1.805181 / 25.4 | element 1 |
| 2 | 18.48 | 4.21 | 1.696797 / 55.5 | element 2 |
| 3 | -651.893 | 0.25 | air |  |
| 4 | 18.345 | 1.8 | 1.696797 / 55.5 | element 3 |
| 5 | 29.55 | d5 | air |  |
| 6 | 27.5 | 0.6 | 1.834807 / 42.7 | element 4 |
| 7 | 4.076 | 1.72 | air |  |
| 8 | -45.434 | 0.6 | 1.804 / 46.6 | element 5 |
| 9 | 7.66 | 0.75 | air |  |
| 10 | 7.275 | 1.29 | 1.92286 / 18.9 | element 6 |
| 11 | 17.489 | d11 | air |  |
| 12 | infinity | 1.1 | air | stop |
| 13 | 9.929 | 2.75 | 1.583126 / 59.4 | element 7, asphere |
| 14 | -21.867 | 0.65 | air | asphere |
| 15 | 12.114 | 0.6 | 1.84666 / 23.9 | element 8 |
| 16 | 7.614 | d16 | air |  |
| 17 | 13.393 | 2.9 | 1.518229 / 58.9 | element 9 |
| 18 | -5.225 | 0.6 | 1.84666 / 23.9 | element 10 |
| 19 | -8.241 | d19 | air |  |
| 20 | infinity | 2.13 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A5 | A7 | A9 |
|---|---|---|---|---|
| 13 | -1.18213 | 2.41938E-06 | -4.67393E-07 | 1.84465E-08 |
| 14 | -13.3778 | -1.79477E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.66 | mm | 0.0106 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 15.08 | mm | 0.0603 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 91.98 | mm | 0.368 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The formula of the aspheric surfaces cannot be read in the text. The terms A', B', C' and D' are
  taken as the powers 3, 5, 7 and 9: with them Examples 2 and 3 are sharp at the wide end (0.4 to
  0.7 micrometers on the axis), and with even powers they are not.
- Misprint corrected: D' of surface 13 is printed as -1.84465e-08. With +1.84465e-08 the light on the
  axis meets within 0.5 micrometers at the wide end, as in Examples 2 and 3; as printed it is 20.
