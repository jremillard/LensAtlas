# Zoom lens, 6 elements, 39.141 to 131.022 mm, f/4.63 to 11.33

- lens: US6236522B1/example-5
- source: US6236522B1
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.141 to 131.022
- f_number: 4.63 to 11.33
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Photographic optical system". It has 6
elements and 2 aspheric surfaces. The focal length is 39.141 to 131.022 mm at f/4.63 to 11.33. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 39.141 | 4.635 | not given | 2 | 3.783 | 15.657 | 9.035804 |
| 2 | 71.614 | 7.25 | not given | 5.448 | 7.322 | 6.772 | 35.204007 |
| 3 | 131.022 | 11.33 | not given | 10.535 | 9.099 | 1.5 | 81.826036 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -36.401 | 1.8 | 1.78472 / 25.68 | element 1 |
| 2 | -77.7501 | 0.15 | air |  |
| 3 | 18.358 | 2.3 | 1.51823 / 58.9 | element 2 |
| 4 | 39.2561 | d4 | air |  |
| 5 | 31.7158 | 2.1 | 1.6727 / 32.1 | element 3 |
| 6 | 86.2527 | 0.9 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -14.4644 | 1.6 | 1.78472 / 25.68 | element 4 |
| 9 | -19.0687 | 3.2501 | air |  |
| 10 | 32.4916 | 3.8 | 1.34 / 90 | element 5 |
| 11 | -15.0021 | d11 | air | asphere |
| 12 | -11.3878 | 1.9 | 1.34 / 90 | element 6, asphere |
| 13 | 41.6406 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | 0.5477 | 1.126E-04 | 5.7306E-07 | -7.3064E-09 | 9.2616E-11 |
| 12 | -1.1911 | 3.8644E-05 | 2.0444E-07 | -2.922E-09 | 4.5848E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.141 | mm | 0.157 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.037 | mm | 0.0361 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 71.614 | mm | 0.286 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 35.204 | mm | 0.141 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 131.022 | mm | 0.524 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 81.831 | mm | 0.327 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 12 is printed as 4.9 and taken as 1.9. As printed,
  the focal length does not follow from the table. A program tried every single wrong digit, lost
  sign and shifted decimal point. This is the change that gives the printed focal length at every
  position and the sharpest picture.
