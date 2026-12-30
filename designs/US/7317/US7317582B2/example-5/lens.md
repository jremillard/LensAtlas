# Zoom projection lens, 16 elements, 21.32 to 28.35 mm, f/2.3

- lens: US7317582B2/example-5
- source: US7317582B2
- example: Working Example 5 (Table 11) in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 21.32 to 28.352
- f_number: 2.3
- half_field_deg: 30.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 16 elements with spherical surfaces only. The focal length is 21.32 to 28.35 mm at
f/2.3, with a half field of 30.9 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d12 | d19 | d25 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 21.32 | 2.3 | 30.9 | 40.8 | 8.15 | 2.43 | 10.88 | 5.481624 |
| 2 | 28.352 | not given | not given | 4.5 | 6.62 | 3.95 | 16.03 | 6.622621 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.3 | 3.2 | 1.78472 / 25.72 | element 1 |
| 2 | 61.092 | 7.6 | air |  |
| 3 | 100.539 | 13 | 1.58913 / 61.25 | element 2 |
| 4 | -639.005 | 0.5 | air |  |
| 5 | 82.393 | 2.7 | 1.497 / 81.61 | element 3 |
| 6 | 35.903 | 10.4 | air |  |
| 7 | 127.653 | 2.3 | 1.497 / 81.61 | element 4 |
| 8 | 42.052 | 24 | air |  |
| 9 | -89.136 | 2.3 | 1.497 / 81.61 | element 5 |
| 10 | 79.123 | 0.7 | air |  |
| 11 | 57.85 | 10 | 1.71736 / 29.5 | element 6 |
| 12 | 199.948 | d12 | air |  |
| 13 | 144.43 | 2.2 | 1.883 / 40.8 | element 7 |
| 14 | 46.361 | 19 | air |  |
| 15 | 109.95 | 5.2 | 1.71736 / 29.5 | element 8 |
| 16 | -89.666 | 15.1 | air |  |
| 17 | infinity | 10 | air | stop |
| 18 | -67.922 | 7.5 | 1.56883 / 56.04 | element 9 |
| 19 | -143.285 | d19 | air |  |
| 20 | 114.85 | 2.1 | 1.835 / 42.98 | element 10 |
| 21 | 48.013 | 4.2 | air |  |
| 22 | 61.255 | 11 | 1.497 / 81.61 | element 11 |
| 23 | -196.811 | 0.4 | air |  |
| 24 | 110.43 | 8.3 | 1.4565 / 90.27 | element 12 |
| 25 | -91.881 | d25 | air |  |
| 26 | 369.544 | 2.1 | 1.834 / 37.34 | element 13 |
| 27 | 53.799 | 3.5 | air |  |
| 28 | 452.303 | 5.9 | 1.497 / 81.61 | element 14 |
| 29 | -69.395 | 3.6 | air |  |
| 30 | -39.47 | 1.8 | 1.834 / 37.34 | element 15 |
| 31 | -47.13 | 0.5 | air |  |
| 32 | 92.644 | 11.5 | 1.4565 / 90.27 | element 16 |
| 33 | -51.636 | d33 | air |  |
| 34 | infinity | 93.5 | 1.5168 / 64.17 | glass block for the prism |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.32 | mm | 0.0853 | printed | Working Example 5 (Table 11) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
