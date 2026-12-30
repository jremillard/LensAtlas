# Zoom projection lens, 16 elements, 37.08 to 55.57 mm, f/2.5

- lens: US7317582B2/example-1
- source: US7317582B2
- example: Working Example 1 (Table 1) in text.md
- type: zoom projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 37.08 to 55.569
- f_number: 2.5
- half_field_deg: 24.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Matsushita for a projector. The rows run from the screen side to the
display. It has 16 elements with spherical surfaces only. The focal length is 37.08 to 55.57 mm at
f/2.5, with a half field of 24.2 degrees at the wide end. The last block of glass stands for the
prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 19.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d33 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 37.08 | 2.5 | 24.2 | 2 | 30 | 19.38 | -0.5643623 |
| 2 | 55.569 | not given | not given | 25.97 | 2 | 28 | -0.3233888 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.344 | 3.4 | 1.78472 / 25.72 | element 1 |
| 2 | 72.165 | 0.8 | air |  |
| 3 | 76.842 | 11.3 | 1.62299 / 58.12 | element 2 |
| 4 | 1533.061 | d4 | air |  |
| 5 | 160.815 | 4.8 | 1.7725 / 49.62 | element 3 |
| 6 | 2545.794 | 0.8 | air |  |
| 7 | 114.985 | 2.5 | 1.497 / 81.61 | element 4 |
| 8 | 26.964 | 10.8 | air |  |
| 9 | -197.147 | 2.1 | 1.497 / 81.61 | element 5 |
| 10 | 35.249 | 1.6 | air |  |
| 11 | 34.148 | 6.2 | 1.7495 / 35.04 | element 6 |
| 12 | 83.884 | 5.8 | air |  |
| 13 | -40.964 | 2 | 1.8042 / 46.5 | element 7 |
| 14 | -66.146 | d14 | air |  |
| 15 | 195.658 | 2 | 1.883 / 40.8 | element 8 |
| 16 | 54.286 | 14.2 | air |  |
| 17 | 115.173 | 4 | 1.5927 / 35.45 | element 9 |
| 18 | -132.468 | 0 | air |  |
| 19 | infinity | 33.7 | air | stop |
| 20 | 192.792 | 7.5 | 1.497 / 81.61 | element 10 |
| 21 | -91.057 | 0.6 | air |  |
| 22 | 44.779 | 8.9 | 1.497 / 81.61 | element 11 |
| 23 | 189.368 | 0.4 | air |  |
| 24 | 225.543 | 2.6 | 1.8042 / 46.5 | element 12 |
| 25 | 50.71 | 14.2 | air |  |
| 26 | 179.268 | 4.7 | 1.7725 / 49.62 | element 13 |
| 27 | 59.193 | 1.9 | air |  |
| 28 | 83.147 | 12 | 1.4565 / 90.27 | element 14 |
| 29 | -51.009 | 2.5 | air |  |
| 30 | -45.165 | 3.5 | 1.834 / 37.34 | element 15 |
| 31 | -63.789 | 0.3 | air |  |
| 32 | 77.189 | 12.2 | 1.4565 / 90.27 | element 16 |
| 33 | -90.597 | d33 | air |  |
| 34 | infinity | 88 | 1.5168 / 64.2 | glass block for the prism |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.08 | mm | 0.148 | printed | Working Example 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the screen is not printed for this lens. The table is traced with light from
  infinity.
- The table was read by an AI from the text of the patent and traced before it was taken.
