# Zoom projection lens, 19 elements, 96.39 to 154.3 mm, f/2.5

- lens: US7317582B2/example-3
- source: US7317582B2
- example: Working Example 3 (Table 7) in text.md
- type: zoom projection lens
- elements: 19
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 96.39 to 154.27
- f_number: 2.5
- half_field_deg: 10.25
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 19 elements with spherical surfaces only. The focal length is 96.39 to 154.3 mm at
f/2.5, with a half field of 10.25 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d20 | d39 | d41 |
|---|---|---|---|---|---|---|---|
| 1 | 96.39 | 2.5 | 10.25 | 6.9 | 34.15 | 11 | 13.63262 |
| 2 | 154.27 | not given | not given | 24.7 | 2.33 | 25.03 | 13.53841 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -168.281 | 3 | 1.58913 / 61.25 | element 1 |
| 2 | -250.323 | 1.2 | air |  |
| 3 | 182.115 | 8.5 | 1.497 / 81.61 | element 2 |
| 4 | -182.115 | 1 | air |  |
| 5 | 76.767 | 8.9 | 1.7725 / 49.62 | element 3 |
| 6 | 1495.473 | 2 | air |  |
| 7 | -1659.724 | 3 | 1.8061 / 33.27 | element 4 |
| 8 | 88.57 | d8 | air |  |
| 9 | 86.983 | 5.7 | 1.7725 / 49.62 | element 5 |
| 10 | -596.427 | 1.1 | air |  |
| 11 | -281.532 | 2.6 | 1.48749 / 70.44 | element 6 |
| 12 | 37.072 | 14.3 | air |  |
| 13 | -118.479 | 2 | 1.48749 / 70.44 | element 7 |
| 14 | 86.916 | 6.5 | air |  |
| 15 | -65.186 | 2.8 | 1.48749 / 70.44 | element 8 |
| 16 | 607.838 | 3.4 | air |  |
| 17 | 125.821 | 6.2 | 1.5927 / 35.45 | element 9 |
| 18 | -134.162 | 2.1 | air |  |
| 19 | -96.116 | 2.6 | 1.58913 / 61.25 | element 10 |
| 20 | -1236.869 | d20 | air |  |
| 21 | infinity | 3 | air | stop |
| 22 | -202.574 | 10.9 | 1.456 / 90.27 | element 11 |
| 23 | -40.888 | 0.8 | air |  |
| 24 | -40.269 | 2.3 | 1.58913 / 61.25 | element 12 |
| 25 | -92.13 | 5.1 | air |  |
| 26 | 129.693 | 10 | 1.4565 / 90.27 | element 13 |
| 27 | -129.693 | 0.5 | air |  |
| 28 | 129.693 | 10 | 1.4565 / 90.27 | element 14 |
| 29 | -129.693 | 4 | air |  |
| 30 | -101.932 | 3 | 1.58913 / 61.25 | element 15 |
| 31 | -674.891 | 27 | air |  |
| 32 | 178.904 | 4 | 1.7725 / 49.62 | element 16 |
| 33 | 85.847 | 5 | air |  |
| 34 | 927.613 | 11.5 | 1.497 / 81.61 | element 17 |
| 35 | -59.13 | 5.5 | air |  |
| 36 | -55.922 | 3 | 1.834 / 37.34 | element 18 |
| 37 | -82.04 | 0.3 | air |  |
| 38 | 91.98 | 8.9 | 1.497 / 81.61 | element 19 |
| 39 | infinity | d39 | air |  |
| 40 | infinity | 93.5 | 1.5168 / 64.17 | glass block for the prism |
| 41 | infinity | d41 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 96.39 | mm | 0.386 | printed | Working Example 3 (Table 7) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
