# Zoom lens, 15 elements, 36.2 to 101.9 mm, f/3.5 to 4.5

- lens: US4666257A/example-2
- source: US4666257A
- example: Numerical Example 2 in text.md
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
| 1 | 36.2 | 3.5 | 30.85 | 1.55 | 19.9 | 1.03 | 38.32419 |
| 2 | 70.1 | not given | not given | 13.57 | 7.88 | 9.97 | 38.3702 |
| 3 | 101.9 | 4.5 | 11.95 | 19.7 | 1.75 | 14.89 | 38.40327 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.21 | 2.3 | 1.80518 / 25.4 | element 1 |
| 2 | 56.68 | 7.43 | 1.6516 / 58.6 | element 2 |
| 3 | -173.13 | 0.12 | air |  |
| 4 | 31.76 | 3.5 | 1.58913 / 61 | element 3 |
| 5 | 54.26 | d5 | air |  |
| 6 | 96.59 | 1.2 | 1.8061 / 40.9 | element 4 |
| 7 | 15.31 | 5.27 | air |  |
| 8 | -38.12 | 1.2 | 1.883 / 40.8 | element 5 |
| 9 | 95.63 | 0.14 | air |  |
| 10 | 32 | 4.51 | 1.80518 / 25.4 | element 6 |
| 11 | -32.05 | 0.85 | air |  |
| 12 | -21.85 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | -83.13 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 55.73 | 2.39 | 1.6516 / 58.6 | element 8 |
| 16 | -214.99 | 0.1 | air |  |
| 17 | 34.1 | 2.54 | 1.6968 / 55.5 | element 9 |
| 18 | 131.87 | 0.1 | air |  |
| 19 | 22.79 | 6.74 | 1.51742 / 52.4 | element 10 |
| 20 | -159.42 | 4.8 | 1.84666 / 23.9 | element 11 |
| 21 | 17.73 | 2.59 | air |  |
| 22 | 42 | 3.12 | 1.59551 / 39.2 | element 12 |
| 23 | -39.82 | d23 | air | asphere |
| 24 | 23.65 | 1.51 | 1.59551 / 39.2 | element 13 |
| 25 | 27.21 | 2.13 | air |  |
| 26 | -473.23 | 1.32 | 1.804 / 46.6 | element 14 |
| 27 | 31.1 | 2.7 | 1.61293 / 37 | element 15 |
| 28 | 105.43 | d28 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 23 | 0 | -7.313E-04 | 1.264E-05 | -2.647E-08 | 1.449E-10 | 2.233E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 70.1 | mm | 0.28 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 101.9 | mm | 0.408 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the asphere is an image in the text. It is read as the circular term plus A times
  the square of the height, B times the fourth power and so on. The term A changes the focal length
  a little; with it the printed focal lengths come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
