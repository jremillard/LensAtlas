# Zoom lens, 18 elements, 36 to 342.08 mm, f/3.4 to 5.7

- lens: US5189557A/example-3
- source: US5189557A
- example: Example 3 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.08
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 18 elements with spherical surfaces only. The focal length is 36 to 342.08 mm at f/3.4 to
5.7, with a half field of 31 to 3.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 1.82 | 36.35 | 3.77 | 18.88 | 12.55 | 46.77312 |
| 2 | 134.32 | not given | 9.15 | 47.88 | 14.16 | 14.98 | 7.67 | 16.62 | 64.90791 |
| 3 | 342.08 | 5.7 | 3.62 | 71.82 | 2.93 | 20.51 | 2.14 | 1.95 | 90.76475 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.212 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.906 | 9 | 1.497 / 81.6 | element 2 |
| 3 | -508.877 | 0.2 | air |  |
| 4 | 71.125 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 496.196 | d5 | air |  |
| 6 | 245.904 | 1.9 | 1.83481 / 42.7 | element 4 |
| 7 | 29.199 | 6.4 | air |  |
| 8 | -71.285 | 1.5 | 1.804 / 46.6 | element 5 |
| 9 | 101.524 | 1 | air |  |
| 10 | 50.586 | 5.4 | 1.84666 / 23.9 | element 6 |
| 11 | -55.915 | 0.5 | air |  |
| 12 | -49.789 | 1.5 | 1.804 / 46.6 | element 7 |
| 13 | 80.389 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 112.769 | 3.3 | 1.60311 / 60.7 | element 8 |
| 16 | -92.849 | 0.2 | air |  |
| 17 | 38.578 | 5.2 | 1.497 / 81.6 | element 9 |
| 18 | -51.195 | 1.5 | 1.84666 / 23.9 | element 10 |
| 19 | -448.31 | d19 | air |  |
| 20 | -45.907 | 1.5 | 1.70154 / 41.2 | element 11 |
| 21 | 33.103 | 3.8 | 1.84666 / 23.9 | element 12 |
| 22 | 404.063 | d22 | air |  |
| 23 | -252.843 | 3.6 | 1.53256 / 45.9 | element 13 |
| 24 | -37.437 | 0.2 | air |  |
| 25 | 184.53 | 3.5 | 1.56444 / 43.8 | element 14 |
| 26 | -90.121 | 0.2 | air |  |
| 27 | 53.324 | 7 | 1.51112 / 60.5 | element 15 |
| 28 | -31.366 | 1.8 | 1.80518 / 25.4 | element 16 |
| 29 | -1238.891 | d29 | air |  |
| 30 | 119.23 | 3.2 | 1.69895 / 30.1 | element 17 |
| 31 | -51.835 | 1.5 | 1.804 / 46.6 | element 18 |
| 32 | 48.272 | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 134.32 | mm | 0.537 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 342.08 | mm | 1.37 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the index after surface 23 as 1.53526. Two digits are exchanged: with 1.53256 the
  printed focal lengths follow at all three positions.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
