# Zoom lens, 11 elements, 1 to 12.39 mm, f/1.65 to 2.3

- lens: US5739961A/example-6
- source: US5739961A
- example: Example 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 12.39
- f_number: 1.65 to 2.3
- half_field_deg: 35 to 3.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 11 elements and 1 aspheric
surface. The focal length is 1 to 12.39 mm at f/1.65 to 2.3, with a half field of 35 to 3.2 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 35 | 0.17 | 4.68 | 1.51 | 0.9448606 |
| 2 | 5.74 | not given | not given | 3.38 | 0.55 | 0.74 | 2.633138 |
| 3 | 12.39 | 2.3 | 3.2 | 4.75 | 0.26 | 1.38 | 0.9091906 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.22 | 0.26 | 1.84666 / 23.8 | element 1 |
| 2 | 6.045 | 0.27 | air |  |
| 3 | 10.123 | 0.74 | 1.6968 / 55.5 | element 2 |
| 4 | -72.25 | 0.04 | air |  |
| 5 | 4.844 | 1.09 | 1.6968 / 55.5 | element 3 |
| 6 | 79.5 | d6 | air |  |
| 7 | 21.018 | 0.17 | 1.7725 / 49.6 | element 4 |
| 8 | 1.334 | 0.57 | air |  |
| 9 | -3.14 | 0.15 | 1.6968 / 55.5 | element 5 |
| 10 | 2.889 | 0.22 | air |  |
| 11 | 3.03 | 0.52 | 1.84666 / 23.8 | element 6 |
| 12 | 110.019 | d12 | air |  |
| 13 | infinity | 0.33 | air | stop |
| 14 | 5.121 | 0.76 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -2.891 | 0.1 | air |  |
| 16 | -2.247 | 0.22 | 1.60342 / 38 | element 8 |
| 17 | -3.77 | d17 | air |  |
| 18 | 4.783 | 0.17 | 1.84666 / 23.8 | element 9 |
| 19 | 2.014 | 0.76 | 1.51823 / 59 | element 10 |
| 20 | -4.742 | 0.22 | air |  |
| 21 | 64.162 | 0.41 | 1.51823 / 59 | element 11 |
| 22 | -6 | 1.09 | air |  |
| 23 | infinity | 1.09 | 1.51633 / 64.2 | filter or cover plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 1.02e-08 | -2.7345E-03 | 2.23193E-04 | 4.46818E-04 | 6.6946E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 6 in text.md |
| f_2 | focal length | position 2 | 5.74 | mm | 0.023 | printed | Example 6 in text.md |
| f_3 | focal length | position 3 | 12.39 | mm | 0.0496 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Misprint: the text prints the radius 4.488 for surface 5. The twin patent US5754346A prints the
  same example with 4.844. With it the three focal lengths follow.
- The radius of surface 3 is 10.132 in the twin patent; 10.123 fits the focal lengths better.
- The table was read by an AI from the text of the patent and traced before it was taken.
