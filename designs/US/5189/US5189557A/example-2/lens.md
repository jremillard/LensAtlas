# Zoom lens, 18 elements, 36 to 342.02 mm, f/3.4 to 5.7

- lens: US5189557A/example-2
- source: US5189557A
- example: Example 2 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 342.02
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 18 elements with spherical surfaces only. The focal length is 36 to 342.02 mm at f/3.4 to
5.7, with a half field of 31 to 3.62 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d23 | d30 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.4 | 31 | 1.57 | 36.32 | 3.19 | 19.72 | 13.92 | 44.80934 |
| 2 | 135.81 | not given | 9.05 | 47.42 | 14.04 | 15.48 | 7.43 | 18.89 | 62.13077 |
| 3 | 342.02 | 5.7 | 3.62 | 71.57 | 3.32 | 20.94 | 1.98 | 1.83 | 89.92955 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 152.525 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.259 | 0.9 | air |  |
| 3 | 76.442 | 9 | 1.497 / 81.6 | element 2 |
| 4 | -460.709 | 0.2 | air |  |
| 5 | 73.385 | 6.8 | 1.497 / 81.6 | element 3 |
| 6 | 622.761 | d6 | air |  |
| 7 | 12695.598 | 1.9 | 1.83481 / 42.7 | element 4 |
| 8 | 31.222 | 6.4 | air |  |
| 9 | -86.957 | 1.5 | 1.804 / 46.6 | element 5 |
| 10 | 87.564 | 1 | air |  |
| 11 | 51.367 | 5.5 | 1.84666 / 23.9 | element 6 |
| 12 | -51.361 | 0.8 | air |  |
| 13 | -49.759 | 1.5 | 1.804 / 46.6 | element 7 |
| 14 | 78.545 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 79.724 | 3.3 | 1.60311 / 60.7 | element 8 |
| 17 | -78.464 | 0.2 | air |  |
| 18 | 34.542 | 5.2 | 1.48749 / 70.2 | element 9 |
| 19 | -65.248 | 1.5 | 1.84666 / 23.9 | element 10 |
| 20 | 207.267 | d20 | air |  |
| 21 | -47.264 | 1.5 | 1.70154 / 41.2 | element 11 |
| 22 | 35.623 | 3.8 | 1.84666 / 23.9 | element 12 |
| 23 | 321.252 | d23 | air |  |
| 24 | -92.593 | 3.6 | 1.5725 / 57.8 | element 13 |
| 25 | -34.689 | 0.2 | air |  |
| 26 | 167.116 | 3.5 | 1.56384 / 60.7 | element 14 |
| 27 | -82.404 | 0.2 | air |  |
| 28 | 43.708 | 7 | 1.497 / 81.6 | element 15 |
| 29 | -33.91 | 1.8 | 1.834 / 37.2 | element 16 |
| 30 | 925.578 | d30 | air |  |
| 31 | 116.459 | 3.2 | 1.72825 / 28.5 | element 17 |
| 32 | -97.569 | 1.5 | 1.804 / 46.6 | element 18 |
| 33 | 45.298 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 135.81 | mm | 0.543 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 342.02 | mm | 1.37 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- From surface 2 on the text prints every glass one line too high. Moved down by one line they give
  the printed focal lengths.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
