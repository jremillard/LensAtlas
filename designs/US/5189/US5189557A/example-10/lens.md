# Zoom lens, 18 elements, 36 to 341.58 mm, f/3.4 to 5.7

- lens: US5189557A/example-10
- source: US5189557A
- example: Example 10 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 341.58
- f_number: 3.4 to 5.7
- half_field_deg: 31 to 3.62
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "High variable magnification range zoom lens".
It has 18 elements with spherical surfaces only. The focal length is 36 to 341.58 mm at f/3.4 to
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
| 1 | 36 | 3.4 | 31 | 2.18 | 36.29 | 3.37 | 18.99 | 12.43 | 45.71659 |
| 2 | 135.15 | not given | 9.09 | 48.03 | 14.01 | 15.13 | 7.23 | 18.41 | 62.01686 |
| 3 | 341.58 | 5.7 | 3.62 | 72.18 | 3.29 | 20.31 | 2.05 | 2.17 | 88.93847 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 151.044 | 3 | 1.834 / 37.2 | element 1 |
| 2 | 76.268 | 0.9 | air |  |
| 3 | 76.46 | 9 | 1.497 / 81.6 | element 2 |
| 4 | -473.959 | 0.2 | air |  |
| 5 | 73.349 | 6.8 | 1.497 / 81.6 | element 3 |
| 6 | 611.904 | d6 | air |  |
| 7 | 1637.251 | 1.9 | 1.83481 / 42.7 | element 4 |
| 8 | 30.503 | 6.4 | air |  |
| 9 | -83.258 | 1.5 | 1.804 / 46.6 | element 5 |
| 10 | 83.835 | 1 | air |  |
| 11 | 50.059 | 5.5 | 1.84666 / 23.9 | element 6 |
| 12 | -50.42 | 0.4 | air |  |
| 13 | -48.545 | 1.5 | 1.804 / 46.6 | element 7 |
| 14 | 76.57 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 79.39 | 3.3 | 1.60311 / 60.7 | element 8 |
| 17 | -77.548 | 0.2 | air |  |
| 18 | 33.819 | 5.2 | 1.48749 / 70.2 | element 9 |
| 19 | -60.779 | 1.5 | 1.84666 / 23.9 | element 10 |
| 20 | 206.673 | d20 | air |  |
| 21 | -48.747 | 1.5 | 1.70154 / 41.2 | element 11 |
| 22 | 33.439 | 3.8 | 1.84666 / 23.9 | element 12 |
| 23 | 318.34 | d23 | air |  |
| 24 | -92.85 | 3.6 | 1.5725 / 57.8 | element 13 |
| 25 | -34.735 | 0.2 | air |  |
| 26 | 134.683 | 3.5 | 1.56384 / 60.7 | element 14 |
| 27 | -85.098 | 0.2 | air |  |
| 28 | 43.341 | 7 | 1.497 / 81.6 | element 15 |
| 29 | -32.777 | 1.8 | 1.834 / 37.2 | element 16 |
| 30 | 529.326 | d30 | air |  |
| 31 | 124.35 | 3.2 | 1.72825 / 28.5 | element 17 |
| 32 | -98.534 | 1.5 | 1.804 / 46.6 | element 18 |
| 33 | 46.183 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 135.15 | mm | 0.541 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 341.58 | mm | 1.37 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- From surface 2 on the text prints the glasses one line too high. Moved down by one line they give
  the printed focal lengths.
- The text prints the field for the wide end only. The other half fields follow from the same
  picture height, 21.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
