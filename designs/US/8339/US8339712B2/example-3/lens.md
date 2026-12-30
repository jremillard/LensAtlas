# Zoom lens, 17 elements, 81.6 to 392 mm, f/4.6 to 5.8

- lens: US8339712B2/example-3
- source: US8339712B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.6 to 392
- f_number: 4.6 to 5.8
- half_field_deg: 14.95 to 3.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus with the same, and method for manufacturing variable magnification optical system". It has
17 elements with spherical surfaces only. The focal length is 81.6 to 392 mm at f/4.6 to 5.8, with a
half field of 14.95 to 3.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d26 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 81.6 | 4.6 | 14.95 | 2.55 | 63.17 | 3.8 | 44.06 | 5.18 | 59.54493 |
| 2 | 200 | 5.4 | 6 | 34.06 | 25.94 | 9.51 | 24.44 | 10.39 | 73.969297 |
| 3 | 392 | 5.8 | 3.05 | 52.41 | 2 | 15.1 | 18.61 | 2 | 88.173252 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 171.6481 | 2.5 | 1.801 / 35 | element 1 |
| 2 | 76.0506 | 10 | 1.49782 / 82.6 | element 2 |
| 3 | -1159.1033 | 0.2 | air |  |
| 4 | 75.7456 | 9.4 | 1.49782 / 82.6 | element 3 |
| 5 | -4872.1548 | d5 | air |  |
| 6 | -328.725 | 1.8 | 1.7725 / 49.6 | element 4 |
| 7 | 73.4374 | 6.1 | 1.78472 / 25.7 | element 5 |
| 8 | -147.7219 | 2.5 | air |  |
| 9 | -443.0291 | 3 | 1.72825 / 28.5 | element 6 |
| 10 | -136.4061 | 1.7 | 1.62299 / 58.2 | element 7 |
| 11 | 58.1952 | 6.7 | air |  |
| 12 | -51.5189 | 2 | 1.7725 / 49.6 | element 8 |
| 13 | 241.1192 | d13 | air |  |
| 14 | 68.8807 | 6 | 1.60311 / 60.7 | element 9 |
| 15 | -72.6635 | 0.2 | air |  |
| 16 | 99.8244 | 5.5 | 1.5168 / 64.1 | element 10 |
| 17 | -79.149 | 2 | 1.84666 / 23.8 | element 11 |
| 18 | -829.9328 | d18 | air |  |
| 19 | -55.7432 | 2 | 1.48749 / 70.5 | element 12 |
| 20 | -144.4046 | 2 | air |  |
| 21 | infinity | d21 | air | stop |
| 22 | 109.936 | 6 | 1.48749 / 70.5 | element 13 |
| 23 | -33.438 | 1.2 | 1.834 / 37.2 | element 14 |
| 24 | -70.6173 | 0.1 | air |  |
| 25 | 52.7594 | 4 | 1.48749 / 70.5 | element 15 |
| 26 | 403.479 | d26 | air |  |
| 27 | 255.8792 | 3.7 | 1.7552 / 27.5 | element 16 |
| 28 | -35.1477 | 1.1 | 1.7725 / 49.6 | element 17 |
| 29 | 37.3687 | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.6 | mm | 0.326 | printed | lens table of Table 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 59.54 | mm | 0.238 | printed | lens table of Table 3 in text.md |
| f_2 | focal length | position 2 | 200 | mm | 0.8 | printed | lens table of Table 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 73.95 | mm | 0.296 | printed | lens table of Table 3 in text.md |
| f_3 | focal length | position 3 | 392 | mm | 1.57 | printed | lens table of Table 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 88.18 | mm | 0.353 | printed | lens table of Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
