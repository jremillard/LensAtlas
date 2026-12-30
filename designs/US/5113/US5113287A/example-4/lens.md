# Zoom lens, 8 elements, 39 to 83 mm, f/3.2 to 7

- lens: US5113287A/example-4
- source: US5113287A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 39 to 83
- f_number: 3.2 to 7
- half_field_deg: 29 to 14.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens with positive power front
lens group and negative power rear lens group". It has 8 elements and 1 aspheric surface. The focal
length is 39 to 83 mm at f/3.2 to 7, with a half field of 29 to 14.5 degrees. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 9. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 39 | 3.2 | 29 | 14.45 | 7.283429 |
| 2 | 83 | 7 | 14.5 | 3.88 | 49.26994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.69 | 2.03 | 1.68893 / 31.1 | element 1 |
| 2 | 51.09 | 1.92 | air |  |
| 3 | -19.23 | 5 | 1.834 / 37.2 | element 2 |
| 4 | 20.01 | 3.32 | 1.51633 / 64.1 | element 3 |
| 5 | -32.02 | 0.4 | air |  |
| 6 | 74.04 | 2.68 | 1.58913 / 61.2 | element 4 |
| 7 | -22.81 | 0.15 | air |  |
| 8 | 354.08 | 2.02 | 1.58913 / 61.2 | element 5 |
| 9 | -40.48 | d9 | air |  |
| 10 | -37.011 | 2.56 | 1.68893 / 31.1 | element 6 |
| 11 | -21.096 | 4.42 | air | asphere |
| 12 | -16.135 | 1.3 | 1.713 / 53.8 | element 7 |
| 13 | -142.031 | 3.21 | air |  |
| 14 | -21.007 | 1.3 | 1.62299 / 58.2 | element 8 |
| 15 | -39.782 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A14 |
|---|---|---|---|---|---|---|
| 11 | 0 | -6.94E-06 | 6.13E-08 | -1.86E-09 | 1.45E-11 | -3.43E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 83 | mm | 0.332 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text only says that the diaphragm is near the first lens group. Examples 5 to 8 print it
  1.2 mm behind this group, so surface 9, the last one of the group, is taken for drawings.
- The last coefficient is printed as "-3.43, D-16" and read as -3.43e-16.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.021 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
