# Zoom lens, 10 elements, 1 to 11.35 mm, f/1.85 to 2.85

- lens: US5739961A/example-13
- source: US5739961A
- example: Example 13 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 11.35
- f_number: 1.85 to 2.85
- half_field_deg: 33.15 to 3.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements and 1 aspheric
surface. The focal length is 1 to 11.35 mm at f/1.85 to 2.85, with a half field of 33.15 to 3.3
degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 33.15 | 0.16 | 3.66 | 1.86 | 0.8843256 |
| 2 | 5.26 | not given | not given | 2.66 | 0.53 | 0.57 | 2.819687 |
| 3 | 11.35 | 2.85 | 3.3 | 3.73 | 0.24 | 1.5 | 1.124833 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.963 | 0.24 | 1.84666 / 23.8 | element 1 |
| 2 | 4.124 | 0.26 | air |  |
| 3 | 7.495 | 0.54 | 1.6968 / 55.5 | element 2 |
| 4 | 46.556 | 0.04 | air |  |
| 5 | 3.721 | 0.92 | 1.6968 / 55.5 | element 3 |
| 6 | 1061.444 | d6 | air |  |
| 7 | 28.012 | 0.16 | 1.7725 / 49.6 | element 4 |
| 8 | 1.114 | 0.51 | air |  |
| 9 | -2.986 | 0.14 | 1.72 / 50.3 | element 5 |
| 10 | 2.561 | 0.2 | air |  |
| 11 | 2.656 | 0.49 | 1.84666 / 23.8 | element 6 |
| 12 | 25.461 | d12 | air |  |
| 13 | infinity | 0.31 | air | stop |
| 14 | 5.414 | 0.71 | 1.58313 / 59.4 | element 7, asphere |
| 15 | -3.525 | d15 | air |  |
| 16 | 7.565 | 0.16 | 1.84666 / 23.8 | element 8 |
| 17 | 2.247 | 0.69 | 1.51633 / 64.2 | element 9 |
| 18 | -4.794 | 0.2 | air |  |
| 19 | -179.888 | 0.39 | 1.51633 / 64.2 | element 10 |
| 20 | -4.091 | 1.02 | air |  |
| 21 | infinity | 1.02 | 1.51633 / 64.2 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 8.7e-09 | -1.25039E-02 | -2.33316E-04 | 3.74479E-05 | -4.44092E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 13 in text.md |
| f_2 | focal length | position 2 | 5.26 | mm | 0.021 | printed | Example 13 in text.md |
| f_3 | focal length | position 3 | 11.35 | mm | 0.0454 | printed | Example 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table is scaled to the focal length 1 at the wide end.
- Published a second time with the same numbers in US5754346A.
- Example 28 of the patent is the same lens.
- The table was read by an AI from the text of the patent and traced before it was taken.
