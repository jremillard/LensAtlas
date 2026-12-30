# Projection lens for a liquid crystal projector, 11 elements, 24.74 mm, f/2

- lens: US5969875A/example-3
- source: US5969875A
- example: Example 3 in text.md
- type: projection lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.74
- f_number: 2
- half_field_deg: 28.15
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Canon Kabushiki Kaisha from the patent "Projecting optical system". It has 11
elements with spherical surfaces only. The focal length is 24.74 mm at f/2, with a half field of
28.15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.59 | 14.8 | 1.51633 / 64.2 | element 1 |
| 2 | -635.78 | 0.2 | air |  |
| 3 | 50.74 | 3.2 | 1.60311 / 60.7 | element 2 |
| 4 | 28.56 | 14.22 | air |  |
| 5 | -81.18 | 2.5 | 1.60311 / 60.7 | element 3 |
| 6 | 28.33 | 9.73 | air |  |
| 7 | -2841.95 | 6 | 1.51633 / 64.2 | element 4 |
| 8 | -49.86 | 10.06 | air |  |
| 9 | -45.19 | 2 | 1.7859 / 44.2 | element 5 |
| 10 | 45.19 | 3.5 | air |  |
| 11 | 65.34 | 8.5 | 1.84666 / 23.8 | element 6 |
| 12 | -65.34 | 8.9 | air |  |
| 13 | -27.75 | 9.95 | 1.60311 / 60.7 | element 7 |
| 14 | -31.43 | 14.2 | air |  |
| 15 | -171.95 | 2.5 | 1.84666 / 23.8 | element 8 |
| 16 | 46.32 | 11.8 | 1.6968 / 55.5 | element 9 |
| 17 | -64.7 | 0.2 | air |  |
| 18 | 97.85 | 6.55 | 1.6968 / 55.5 | element 10 |
| 19 | -129.69 | 15 | air |  |
| 20 | infinity | 59 | air | stop |
| 21 | 32.36 | 8 | 1.51633 / 64.2 | element 11 |
| 22 | infinity | 9.4513 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.74 | mm | 0.21 | printed | Example 3 in text.md |
| f2 | focal length of the last element, surfaces 21 and 22 |  | 62.67 | mm | 0.02 | printed | Table 1 in text.md (2.533 times the focal length) |
| f1 | focal length of surfaces 1 to 19 |  | 32.24 | mm | 0.17 | printed | Table 1 in text.md (1.303 times the focal length) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two slips of the table are corrected: "d4 = 1.51633" is the index n4 of surface 7, and "r11 =
  8.50" is the thickness d11.
- The table gives a focal length of 24.545 mm, 0.8 % shorter than the printed 24.74 mm, and the
  first group is 0.5 % too short in the same way. The last element fits exactly. So one number of
  the first group is probably slightly misprinted. Several small changes would repair it, among them
  28.7 or 28.8 for the radius of surface 6 (28.33), so the table is kept as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
