# Zoom projection lens, 13 elements, 55.87 to 92.5 mm, f/2.5

- lens: US7317582B2/example-comparative-1
- source: US7317582B2
- example: Comparative Example 1 (Table 5) in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 55.87 to 92.498
- f_number: 2.5
- half_field_deg: 16.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 13 elements with spherical surfaces only. The focal length is 55.87 to 92.5 mm at
f/2.5, with a half field of 16.7 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d27 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 55.87 | 2.5 | 16.7 | 6.7 | 26.63 | 10.56 | 3.537451 |
| 2 | 92.498 | not given | not given | 30.55 | 3.83 | 16.29 | 2.97499 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 95.131 | 3 | 1.78472 / 25.72 | element 1 |
| 2 | 56.899 | 2 | air |  |
| 3 | 63.005 | 10.9 | 1.6968 / 55.46 | element 2 |
| 4 | -338.163 | d4 | air |  |
| 5 | 796.702 | 1.6 | 1.497 / 81.61 | element 3 |
| 6 | 29.716 | 9.8 | air |  |
| 7 | -45.343 | 1.3 | 1.497 / 81.61 | element 4 |
| 8 | 72.031 | 0.2 | air |  |
| 9 | 54.448 | 2.5 | 1.7495 / 35.3 | element 5 |
| 10 | 390.826 | d10 | air |  |
| 11 | infinity | 17.7 | air | stop |
| 12 | -28.802 | 11.9 | 1.5168 / 64.2 | element 6 |
| 13 | -36.578 | 1.6 | air |  |
| 14 | 66.302 | 13.5 | 1.497 / 81.61 | element 7 |
| 15 | -79.659 | 0.6 | air |  |
| 16 | 73.506 | 8.6 | 1.497 / 81.61 | element 8 |
| 17 | -3758.63 | 3.6 | air |  |
| 18 | -80.693 | 3.2 | 1.8042 / 46.5 | element 9 |
| 19 | -2013.269 | 17.6 | air |  |
| 20 | 102.089 | 3.7 | 1.7725 / 49.62 | element 10 |
| 21 | 50.32 | 4.3 | air |  |
| 22 | 114.274 | 11.1 | 1.4565 / 90.27 | element 11 |
| 23 | -57.604 | 2.6 | air |  |
| 24 | -46.139 | 3.7 | 1.834 / 37.34 | element 12 |
| 25 | -78.213 | 0.3 | air |  |
| 26 | 108.833 | 12.9 | 1.4565 / 90.27 | element 13 |
| 27 | -87.624 | d27 | air |  |
| 28 | infinity | 88 | 1.5168 / 64.17 | glass block for the prism |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 55.87 | mm | 0.223 | printed | Comparative Example 1 (Table 5) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
