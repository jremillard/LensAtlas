# Zoom lens, 16 elements, 1 to 9.38 mm, f/1.25 to 1.75

- lens: US4934796A/example-3
- source: US4934796A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 9.38
- f_number: 1.25 to 1.75
- half_field_deg: 25.8 to 2.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements and 1 aspheric
surface. The focal length is 1 to 9.38 mm at f/1.25 to 1.75, with a half field of 25.8 to 2.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.25 | 25.8 | 0.1639 | 4.3865 | 0.3524 | 0.5693868 |
| 2 | 3.42 | not given | not given | 3.0625 | 0.9004 | 0.9399 | 0.5700781 |
| 3 | 9.38 | 1.75 | 2.95 | 4.3001 | 0.3896 | 0.2131 | 0.5723667 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.793 | 0.284 | 1.80518 / 25.4 | element 1 |
| 2 | 5.846 | 1.056 | 1.60311 / 60.7 | element 2 |
| 3 | -15.311 | 0.022 | air |  |
| 4 | 4.891 | 0.556 | 1.6968 / 55.5 | element 3 |
| 5 | 10.825 | d5 | air |  |
| 6 | 16.38 | 0.125 | 1.834 / 37.2 | element 4 |
| 7 | 1.876 | 0.537 | air |  |
| 8 | -2.246 | 0.102 | 1.71299 / 53.8 | element 5 |
| 9 | 2.247 | 0.397 | 1.84666 / 23.9 | element 6 |
| 10 | -18.91 | d10 | air |  |
| 11 | -3.676 | 0.136 | 1.71999 / 50.3 | element 7 |
| 12 | 4.372 | 0.295 | 1.80518 / 25.4 | element 8 |
| 13 | 63.754 | d13 | air |  |
| 14 | 7.323 | 0.636 | 1.60311 / 60.7 | element 9 |
| 15 | -3.863 | 0.113 | air |  |
| 16 | infinity | 0.227 | air | stop |
| 17 | 4.816 | 0.909 | 1.58313 / 59.4 | element 10, asphere |
| 18 | -3.499 | 0.037 | air |  |
| 19 | -3.207 | 0.17 | 1.80518 / 25.4 | element 11 |
| 20 | 27.654 | 0.017 | air |  |
| 21 | 2.653 | 0.715 | 1.60311 / 60.7 | element 12 |
| 22 | -21.911 | 1.454 | air |  |
| 23 | 27.384 | 0.102 | 1.834 / 37.2 | element 13 |
| 24 | 1.681 | 0.147 | air |  |
| 25 | 4.572 | 0.295 | 1.60311 / 60.7 | element 14 |
| 26 | -4.466 | 0.017 | air |  |
| 27 | 2.015 | 0.363 | 1.58267 / 46.4 | element 15 |
| 28 | 93.461 | 0.568 | air |  |
| 29 | infinity | 0.681 | 1.51633 / 64.1 | element 16 |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | -5.44E-03 | -1.092E-03 | 3.687E-04 | -1.189E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 3.42 | mm | 0.0137 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 9.38 | mm | 0.0375 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide end.
- The table was read by an AI from the text of the patent and traced before it was taken.
