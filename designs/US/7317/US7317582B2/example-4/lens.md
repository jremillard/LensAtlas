# Zoom projection lens, 17 elements, 27.84 to 37.84 mm, f/2.5

- lens: US7317582B2/example-4
- source: US7317582B2
- example: Working Example 4 (Table 9) in text.md
- type: zoom projection lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 27.84 to 37.836
- f_number: 2.5
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 17 elements with spherical surfaces only. The focal length is 27.84 to 37.84 mm at
f/2.5, with a half field of 30.9 degrees at the wide end. The last block of glass stands for the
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

| position | focal length | F-number | half field (deg) | d12 | d19 | d27 | d35 | d37 |
|---|---|---|---|---|---|---|---|---|
| 1 | 27.84 | 2.5 | 30.9 | 46.8 | 10.6 | 3.17 | 14.41 | 4.893741 |
| 2 | 37.836 | not given | not given | 5.9 | 9.18 | 4.61 | 21.98 | 4.910273 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95 | 3.3 | 1.78472 / 25.72 | element 1 |
| 2 | 59.51 | 8.4 | air |  |
| 3 | 102.25 | 13.2 | 1.58913 / 61.25 | element 2 |
| 4 | -487 | 0.8 | air |  |
| 5 | 66.87 | 2.5 | 1.497 / 81.61 | element 3 |
| 6 | 33.58 | 15 | air |  |
| 7 | -221.56 | 2 | 1.497 / 81.61 | element 4 |
| 8 | 45.2 | 7 | air |  |
| 9 | 260 | 2 | 1.497 / 81.61 | element 5 |
| 10 | 65.24 | 0.9 | air |  |
| 11 | 46.3 | 7 | 1.71736 / 29.5 | element 6 |
| 12 | 123 | d12 | air |  |
| 13 | 67.7 | 2.6 | 1.883 / 40.8 | element 7 |
| 14 | 35.65 | 22.8 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 131.5 | 4.3 | 1.71736 / 29.5 | element 8 |
| 17 | -90.8 | 15.2 | air |  |
| 18 | -54.2 | 9.8 | 1.56883 / 56.04 | element 9 |
| 19 | -41.54 | d19 | air |  |
| 20 | -48.75 | 2.6 | 1.835 / 42.98 | element 10 |
| 21 | 133.5 | 0.5 | air |  |
| 22 | 169 | 8.6 | 1.497 / 81.61 | element 11 |
| 23 | -62.14 | 0.5 | air |  |
| 24 | -6982 | 5.7 | 1.497 / 81.61 | element 12 |
| 25 | -81.8 | 0.3 | air |  |
| 26 | 70.6 | 10.9 | 1.4565 / 90.27 | element 13 |
| 27 | -120 | d27 | air |  |
| 28 | 380 | 2.7 | 1.834 / 37.34 | element 14 |
| 29 | 60.1 | 4.5 | air |  |
| 30 | 257 | 7.5 | 1.497 / 81.61 | element 15 |
| 31 | -102 | 4.7 | air |  |
| 32 | -46.3 | 2.5 | 1.834 / 37.34 | element 16 |
| 33 | -50.9 | 0.7 | air |  |
| 34 | 168.29 | 10 | 1.4565 / 90.27 | element 17 |
| 35 | -93.8 | d35 | air |  |
| 36 | infinity | 88 | 1.5168 / 64.17 | glass block for the prism |
| 37 | infinity | d37 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.84 | mm | 0.111 | printed | Working Example 4 (Table 9) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
