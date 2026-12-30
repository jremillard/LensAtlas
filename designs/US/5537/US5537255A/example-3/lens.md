# Zoom lens, 12 elements, 1 to 10 mm, f/1.65 to 1.9

- lens: US5537255A/example-3
- source: US5537255A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.65 to 1.9
- half_field_deg: 28.6 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 12 elements and 1 aspheric
surface. The focal length is 1 to 10 mm at f/1.65 to 1.9, with a half field of 28.6 to 3.1 degrees.
The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 28.6 | 0.16 | 4.36 | 4.19 | 0.36 | 0.7253066 |
| 2 | 3.1 | not given | not given | 2.65 | 1.87 | 2.42 | 2.13 | 0.7285918 |
| 3 | 10 | 1.9 | 3.1 | 4.3 | 0.22 | 4.19 | 0.36 | 0.7357444 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.165 | 0.345 | 1.84666 / 23.8 | element 1 |
| 2 | 4.862 | 1.454 | 1.60311 / 60.7 | element 2 |
| 3 | -45.916 | 0.036 | air |  |
| 4 | 5.564 | 0.545 | 1.6968 / 55.5 | element 3 |
| 5 | 12.817 | d5 | air |  |
| 6 | 8.554 | 0.163 | 1.883 / 40.8 | element 4 |
| 7 | 1.59 | 0.554 | air |  |
| 8 | -2.6 | 0.163 | 1.6968 / 55.5 | element 5 |
| 9 | 2.396 | 0.181 | air |  |
| 10 | 2.821 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | -89.503 | d11 | air |  |
| 12 | -18.517 | 0.145 | 1.60311 / 60.7 | element 7 |
| 13 | 2.879 | 0.909 | air |  |
| 14 | infinity | 0.272 | air | stop |
| 15 | 5.932 | 0.8 | 1.58313 / 59.4 | element 8, asphere |
| 16 | -3.558 | d16 | air |  |
| 17 | -22.271 | 0.363 | 1.48749 / 70.2 | element 9 |
| 18 | -10.976 | 0.027 | air |  |
| 19 | 9.225 | 0.2 | 1.80518 / 25.4 | element 10 |
| 20 | 3.168 | 1.09 | 1.48749 / 70.2 | element 11 |
| 21 | -5.29 | d21 | air |  |
| 22 | 4.356 | 0.454 | 1.48749 / 70.2 | element 12 |
| 23 | 98.536 | 0.727 | air |  |
| 24 | infinity | 0.454 | 1.51633 / 64.2 | plate |
| 25 | infinity | 3.636 | 1.60342 / 38 | plate |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.55 | -1.767E-03 | -1.344E-04 | 1.869E-04 | -4.102E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 3.1 | mm | 0.0124 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.058 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a wide-angle focal length of 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
