# Projection lens, 16 elements, 15.37 mm, f/2.5

- lens: US7317582B2/example-8
- source: US7317582B2
- example: Working Example 8 (Table 17) in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 15.295 to 15.373
- f_number: 2.5
- half_field_deg: 36.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Matsushita for a projector. The rows run from the screen side to the display.
It has 16 elements with spherical surfaces only. The focal length is 15.37 mm at f/2.5, with a half
field of 36.7 degrees. The last block of glass stands for the prism and the cover glass of the
display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d12 | d18 | d33 | d35 |
|---|---|---|---|---|---|---|---|---|
| 1 | 15.373 | 1000 | 2.5 | 36.7 | 76.418 | 29.981 | 3.978 | 9.845471 |
| 2 | 15.33 | 2000 | not given | not given | 75.318 | 31.08 | 3.45 | 9.850086 |
| 3 | 15.295 | 3000 | not given | not given | 75.018 | 31.381 | 3.299 | 9.851145 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.779 | 5.8 | 1.78472 / 25.72 | element 1 |
| 2 | 65.775 | 18.1 | air |  |
| 3 | 158.849 | 4.4 | 1.497 / 81.61 | element 2 |
| 4 | 75.613 | 14.5 | air |  |
| 5 | 405.447 | 12.8 | 1.58913 / 61.25 | element 3 |
| 6 | -163.568 | 1 | air |  |
| 7 | 294.509 | 3.5 | 1.497 / 81.61 | element 4 |
| 8 | 60.801 | 13.8 | air |  |
| 9 | -396.87 | 3.5 | 1.497 / 81.61 | element 5 |
| 10 | 85.754 | 1 | air |  |
| 11 | 51.094 | 12.2 | 1.7495 / 35.04 | element 6 |
| 12 | 66.005 | d12 | air |  |
| 13 | 14684.672 | 5.3 | 1.618 / 63.4 | element 7 |
| 14 | 38.696 | 1 | air |  |
| 15 | 51.369 | 12 | 1.71736 / 29.5 | element 8 |
| 16 | 109.984 | 21.8 | air |  |
| 17 | 226.742 | 4.3 | 1.497 / 81.6 | element 9 |
| 18 | 126.175 | d18 | air |  |
| 19 | infinity | 15.6 | air | stop |
| 20 | 80.27 | 6.6 | 1.64769 / 33.84 | element 10 |
| 21 | 1067.34 | 18.5 | air |  |
| 22 | -414.593 | 8 | 1.497 / 81.61 | element 11 |
| 23 | -37.826 | 1 | air |  |
| 24 | -37.398 | 3.5 | 1.6968 / 55.46 | element 12 |
| 25 | -77.336 | 31 | air |  |
| 26 | 100.586 | 5.1 | 1.834 / 37.2 | element 13 |
| 27 | 65.686 | 1.9 | air |  |
| 28 | 114.898 | 11 | 1.4565 / 90.3 | element 14 |
| 29 | -31.889 | 0.2 | air |  |
| 30 | -31.868 | 3.2 | 1.834 / 37.2 | element 15 |
| 31 | -74.308 | 0.2 | air |  |
| 32 | 158.251 | 8.7 | 1.497 / 81.6 | element 16 |
| 33 | -62.224 | d33 | air |  |
| 34 | infinity | 93.5 | 1.5168 / 64.17 | glass block for the prism |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 15.33 | mm | 0.0613 | printed | Working Example 8 (Table 17) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The three positions are the focus settings for screens 1, 2 and 3 m away. The focal length is
  printed once, without a distance; the middle setting gives 15.31.
- Condition (25), f/f2 of the second group, is printed as -0.016; the table gives -0.163.
- The table was read by an AI from the text of the patent and traced before it was taken.
