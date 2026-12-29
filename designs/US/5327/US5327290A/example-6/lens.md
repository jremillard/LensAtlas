# Zoom lens, 4 elements, 29 to 67.5 mm, f/3.6 to 8.4

- lens: US5327290A/example-6
- source: US5327290A
- example: Example 6, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 67.5
- f_number: 3.6 to 8.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Compact size zoom lens system". It
has 4 elements and 5 aspheric surfaces. The focal length is 29 to 67.5 mm at f/3.6 to 8.4. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 |
|---|---|---|---|---|---|
| 1 | 29 | 3.6 | not given | 14.394 | 5.794262 |
| 2 | 44.2 | 5.5 | not given | 8.151 | 21.283929 |
| 3 | 67.5 | 8.4 | not given | 4.04 | 45.020773 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -57.697 | 4.35 | 1.683 / 31.52 | element 1, asphere |
| 2 | 50.091 | 4.11 | air | asphere |
| 3 | 26.165 | 3.5 | 1.51728 / 69.68 | element 2 |
| 4 | -12.491 | d4 | air | asphere |
| 5 | -18.38 | 3 | 1.683 / 31.52 | element 3, asphere |
| 6 | -14.084 | 5.226 | air |  |
| 7 | -10.28 | 1.044 | 1.781 / 44.55 | element 4, asphere |
| 8 | -45.743 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -0.11953 | -9.1081E-05 | 6.3195E-07 | -8.6078E-09 |
| 2 | -0.11075 | 4.7953E-05 | 1.8789E-06 | -1.1747E-09 |
| 4 | -0.05303 | 2.1869E-05 | 8.0788E-09 | 7.4423E-10 |
| 5 | -0.07142 | 1.6011E-05 | -1.7117E-07 | 2.5878E-11 |
| 7 | -0.46873 | -3.9602E-05 | -5.791E-07 | 1.7833E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 44.2 | mm | 0.177 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 67.5 | mm | 0.27 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
