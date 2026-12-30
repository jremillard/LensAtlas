# Zoom projection lens, 15 elements, 55.83 to 92.72 mm, f/2.4

- lens: US7317582B2/example-2
- source: US7317582B2
- example: Working Example 2 (Table 3) in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 55.83 to 92.716
- f_number: 2.4
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 15 elements with spherical surfaces only. The focal length is 55.83 to 92.72 mm at
f/2.4, with a half field of 16.7 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d31 | d33 |
|---|---|---|---|---|---|---|---|
| 1 | 55.83 | 2.4 | 16.7 | 3.6 | 28.32 | 10 | 9.732757 |
| 2 | 92.716 | not given | not given | 24.6284 | 7.2592 | 20.9021 | 9.261304 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.995 | 2.9 | 1.78472 / 25.72 | element 1 |
| 2 | 53.333 | 2.6 | air |  |
| 3 | 55.903 | 10.7 | 1.6968 / 55.46 | element 2 |
| 4 | 24386.946 | d4 | air |  |
| 5 | 201.376 | 5.2 | 1.7725 / 49.62 | element 3 |
| 6 | -4186.792 | 1 | air |  |
| 7 | 95.797 | 2.2 | 1.497 / 81.61 | element 4 |
| 8 | 29.92 | 14.4 | air |  |
| 9 | -77.957 | 2.5 | 1.7725 / 49.62 | element 5 |
| 10 | 87.234 | 1.7 | air |  |
| 11 | 58.021 | 5.9 | 1.84666 / 23.78 | element 6 |
| 12 | -343.528 | 1.7 | air |  |
| 13 | -55.209 | 2.4 | 1.835 / 42.98 | element 7 |
| 14 | 916.12 | d14 | air |  |
| 15 | infinity | 18.2 | air | stop |
| 16 | -29.443 | 11.2 | 1.5168 / 64.2 | element 8 |
| 17 | -37.176 | 1.5 | air |  |
| 18 | 62.585 | 12.8 | 1.497 / 81.61 | element 9 |
| 19 | -77.869 | 0.6 | air |  |
| 20 | 73.217 | 8.2 | 1.497 / 81.61 | element 10 |
| 21 | -228.864 | 3.4 | air |  |
| 22 | -75.455 | 3 | 1.8042 / 46.5 | element 11 |
| 23 | 553.971 | 16.5 | air |  |
| 24 | 106.906 | 3.5 | 1.7725 / 49.62 | element 12 |
| 25 | 47.664 | 4.1 | air |  |
| 26 | 144.895 | 10.5 | 1.4565 / 90.27 | element 13 |
| 27 | -68.374 | 2.5 | air |  |
| 28 | -51.129 | 3.5 | 1.834 / 37.34 | element 14 |
| 29 | -72.664 | 0.3 | air |  |
| 30 | 66.746 | 12.2 | 1.4565 / 90.27 | element 15 |
| 31 | -139.985 | d31 | air |  |
| 32 | infinity | 88 | 1.5168 / 64.17 | glass block for the prism |
| 33 | infinity | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.83 | mm | 0.223 | printed | Working Example 2 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
