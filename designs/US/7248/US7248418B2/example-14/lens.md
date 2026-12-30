# Zoom lens, 9 elements, 6.3 to 23.3 mm, f/2.4 to 5.7

- lens: US7248418B2/example-14
- source: US7248418B2
- example: Example 14, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.3 to 23.3
- f_number: 2.4 to 5.7
- half_field_deg: 29.3 to 8.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 3 aspheric surfaces. The focal length is 6.3 to 23.3 mm
at f/2.4 to 5.7, with a half field of 29.3 to 8.5 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d10 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.3 | 2.4 | 29.3 | 0.521 | 11.962 | 7.311 | 0.2 | 0.596617 |
| 2 | not given | not given | not given | 4.808 | 3.713 | 6.29 | 5.183 | 0.524649 |
| 3 | 23.3 | 5.7 | 8.5 | 1.762 | 0.255 | 5.677 | 12.3 | 0.326708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.611 | 0.85 | 1.9229 / 18.9 | element 1 |
| 2 | 10.025 | 2.221 | air |  |
| 3 | infinity | 10.2 | 1.804 / 46.6 |  |
| 4 | infinity | 0.49 | air |  |
| 5 | -38.404 | 1.18 | 1.699 / 30.1 | element 2 |
| 6 | -14.412 | d6 | air |  |
| 7 | -12.722 | 0.4 | 1.744 / 44.8 | element 3 |
| 8 | 14.684 | 0.2 | air |  |
| 9 | 13.385 | 1.234 | 1.9229 / 18.9 | element 4 |
| 10 | 85.033 | d10 | air |  |
| 11 | 6.786 | 3.405 | 1.4875 / 70.2 | element 5 |
| 12 | -6.2 | 0.35 | 1.834 / 37.2 | element 6 |
| 13 | -54.737 | 0.285 | air | asphere |
| 14 | 7.224 | 2.307 | 1.4875 / 70.2 | element 7, asphere |
| 15 | -6.588 | 0.05 | air | asphere |
| 16 | 7.601 | 0.8 | 1.834 / 37.2 | element 8 |
| 17 | 4.467 | d17 | air |  |
| 18 | -5.991 | 0.5 | 1.834 / 37.2 | element 9 |
| 19 | -19.654 | d19 | air |  |
| 20 | infinity | 0.6 | 1.5163 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | 1.5464E-04 | 2.3539E-05 | 1.4487E-06 | -5.7241E-08 |
| 14 | 0 | -1.4805E-03 | -5.0395E-06 | 1.7754E-06 | -1.2369E-08 |
| 15 | 0 | 4.1729E-04 | -4.3939E-05 | 2.5998E-06 | -2.8596E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.3 | mm | 0.051 | printed | lens table of Example 14 in text.md |
| f_3 | focal length | position 3 | 23.3 | mm | 0.0932 | printed | lens table of Example 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints no focal length for position 2.
- Stop: the text says that it is on the object side of the third lens unit and gives no distance.
- The focal length of position 2 is not printed.
