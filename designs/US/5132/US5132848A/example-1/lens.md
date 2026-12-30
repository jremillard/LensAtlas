# Video lens, 13 elements, 1 to 2.95 mm, f/1.85 to 3.6

- lens: US5132848A/example-1
- source: US5132848A
- example: Example 1 in text.md
- type: video lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.95
- f_number: 1.85 to 3.6
- half_field_deg: 37.835 to 14.74
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Wideangle four group zoom lens". It has 13
elements with spherical surfaces only. The focal length is 1 to 2.95 mm at f/1.85 to 3.6, with a
half field of 37.835 to 14.74 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d17 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 37.835 | 5.19 | 0.29 | 1.55 | 1.044 |
| 2 | 1.94 | not given | not given | 1.43 | 0.97 | 0.87 | 1.7274 |
| 3 | 2.95 | 3.6 | 14.74 | 0.48 | 1.65 | 0.19 | 2.403 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.693 | 0.446 | 1.80518 / 25.4 | element 1 |
| 2 | -51.693 | 0.038 | air |  |
| 3 | 6.644 | 0.233 | 1.7725 / 49.6 | element 2 |
| 4 | 1.987 | 1.165 | air |  |
| 5 | -57.959 | 0.233 | 1.7725 / 49.6 | element 3 |
| 6 | 3.352 | 0.058 | air |  |
| 7 | 2.79 | 0.543 | 1.80518 / 25.4 | element 4 |
| 8 | 6.158 | d8 | air |  |
| 9 | 94.944 | 0.135 | 1.7495 / 35.3 | element 5 |
| 10 | 2.98 | 0.543 | 1.58913 / 61.2 | element 6 |
| 11 | -4.381 | 0.029 | air |  |
| 12 | 2.798 | 0.485 | 1.51633 / 64.1 | element 7 |
| 13 | -18.658 | d13 | air |  |
| 14 | infinity | 0.388 | air | stop |
| 15 | -3.775 | 0.349 | 1.64769 / 33.8 | element 8 |
| 16 | -1.789 | 0.135 | 1.6968 / 55.5 | element 9 |
| 17 | 6.016 | d17 | air |  |
| 18 | -42.762 | 0.349 | 1.6968 / 55.5 | element 10 |
| 19 | -3.736 | 0.029 | air |  |
| 20 | 4.642 | 0.776 | 1.58913 / 61.2 | element 11 |
| 21 | -1.585 | 0.194 | 1.80518 / 25.4 | element 12 |
| 22 | -3.185 | 0.776 | air |  |
| 23 | infinity | 1.165 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 1.044 | mm | 0.008 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 1.94 | mm | 0.00776 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 2.95 | mm | 0.0118 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 2.403 | mm | 0.008 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- R3 is printed as -6.644. With +6.644 the printed focal lengths 1.00, 1.94 and 2.95 and the printed
  image distances 1.044 and 2.403 come out (0.616 to 2.26 with the minus sign). +6.644 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
