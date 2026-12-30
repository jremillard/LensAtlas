# Zoom lens, 15 elements, 36.2 to 101.9 mm, f/3.5 to 4.5

- lens: US4666257A/example-3
- source: US4666257A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.9
- f_number: 3.5 to 4.5
- half_field_deg: 30.85 to 11.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements and 1
aspheric surface. The focal length is 36.2 to 101.9 mm at f/3.5 to 4.5, with a half field of 30.85
to 11.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 3.5 | 30.85 | 1.55 | 19.56 | 1.56 | 37.56728 |
| 2 | 70.1 | not given | not given | 13.57 | 7.55 | 10.5 | 37.56715 |
| 3 | 101.9 | 4.5 | 11.95 | 19.7 | 1.41 | 15.42 | 37.59912 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.01 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 58.98 | 7.51 | 1.6516 / 58.6 | element 2 |
| 3 | -168.16 | 0.12 | air |  |
| 4 | 31.86 | 3.52 | 1.58913 / 61 | element 3 |
| 5 | 54.68 | d5 | air |  |
| 6 | 98.12 | 1.2 | 1.8061 / 40.9 | element 4 |
| 7 | 15.33 | 5.23 | air |  |
| 8 | -38.16 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 105.06 | 0.14 | air |  |
| 10 | 32.42 | 4.38 | 1.80518 / 25.4 | element 6 |
| 11 | -33.12 | 0.98 | air |  |
| 12 | -22.19 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | -84.08 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 55.83 | 2.3 | 1.6516 / 58.6 | element 8 |
| 16 | -208.99 | 0.1 | air |  |
| 17 | 35.59 | 2.69 | 1.6968 / 55.5 | element 9 |
| 18 | 140.96 | 0.1 | air |  |
| 19 | 21.9 | 6.84 | 1.51742 / 52.4 | element 10 |
| 20 | -156.53 | 4.8 | 1.84666 / 23.9 | element 11 |
| 21 | 17.5 | 2.96 | air |  |
| 22 | 45.3 | 3.06 | 1.59551 / 39.2 | element 12, asphere |
| 23 | -36.58 | d23 | air |  |
| 24 | 23 | 1.44 | 1.59551 / 39.2 | element 13 |
| 25 | 25.66 | 2.07 | air |  |
| 26 | -215.07 | 1.32 | 1.804 / 46.6 | element 14 |
| 27 | 31.74 | 2.7 | 1.61293 / 37 | element 15 |
| 28 | 189.56 | d28 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 22 | 0 | 7.3E-04 | -1.264E-05 | 2.647E-08 | -1.45E-10 | -2.23E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 70.1 | mm | 0.28 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the asphere is an image in the text. It is read as the circular term plus A times
  the square of the height, B times the fourth power and so on. The term A changes the focal length
  a little; with it the printed focal lengths come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
