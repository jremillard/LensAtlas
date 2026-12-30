# Zoom lens, 10 elements, 6.3 to 22.7 mm, f/2.4 to 5.8

- lens: US7248418B2/example-18
- source: US7248418B2
- example: Example 18, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 22.7
- f_number: 2.4 to 5.8
- half_field_deg: 29.3 to 8.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 10 elements and 3 aspheric surfaces. The focal length is 6.3 to 22.7 mm
at f/2.4 to 5.8, with a half field of 29.3 to 8.8 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d9 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.4 | 29.3 | 1.672 | 10.421 | 6.329 | 0.2 | 0.583258 |
| 2 | not given | not given | not given | 4.928 | 3.328 | 5.369 | 4.997 | 0.520288 |
| 3 | 22.7 | 5.8 | 8.8 | 1.559 | 0.1 | 4.781 | 12.182 | 0.333074 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.853 | 0.85 | 1.9229 / 18.9 | element 1 |
| 2 | 9.459 | 2.345 | air |  |
| 3 | infinity | 10.2 | 1.8467 / 23.8 |  |
| 4 | infinity | 0.706 | air |  |
| 5 | -23.541 | 1.113 | 1.8052 / 25.4 | element 2 |
| 6 | -13.196 | d6 | air |  |
| 7 | -10.806 | 0.4 | 1.6177 / 49.8 | element 3 |
| 8 | 9.219 | 1.256 | 1.8467 / 23.8 | element 4 |
| 9 | 52.946 | d9 | air |  |
| 10 | 9.977 | 0.9 | 1.5163 / 64.1 | element 5 |
| 11 | 11.321 | 0.05 | air |  |
| 12 | 6.284 | 3.074 | 1.4875 / 70.2 | element 6 |
| 13 | -6.819 | 0.32 | 1.834 / 37.2 | element 7 |
| 14 | -11015.044 | 0.2 | air |  |
| 15 | 7.549 | 2.589 | 1.4875 / 70.2 | element 8, asphere |
| 16 | -6.325 | 0.175 | air | asphere |
| 17 | -390.475 | 2 | 1.834 / 37.2 | element 9 |
| 18 | 13.185 | d18 | air | asphere |
| 19 | -6.148 | 0.5 | 1.804 / 46.6 | element 10 |
| 20 | -21.695 | d20 | air |  |
| 21 | infinity | 0.6 | 1.5163 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 0 | -8.8222E-04 | -2.4577E-05 | -1.152E-06 | -1.1257E-07 |
| 16 | 0 | 1.4185E-03 | -8.4337E-05 | 2.5229E-06 | -1.2053E-07 |
| 18 | 0 | 3.0022E-04 | 6.2597E-05 | 1.2883E-06 | -2.7774E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 18 in text.md |
| f_3 | focal length | position 3 | 22.7 | mm | 0.0908 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the text says that it is on the object side of the third lens unit and gives no distance.
- The focal length of position 2 is not printed.
