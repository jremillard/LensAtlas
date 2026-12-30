# Telephoto projection zoom 165.2 to 231.1 mm, example 2

- lens: US9348124B2/example-2
- source: US9348124B2
- example: Tables 5 to 7 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Long zoom lens for projectors with three modulators, 14 elements in 6 groups and a prism. By Seiko
Epson Corporation, from the patent "Projection system and projection-type image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 20000 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 22.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d13 | d15 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 165.2 | 2 | 7.6 | 3.47 | 48.3 | 1 | 33.24 | 16.37 | 39.04 |
| 2 | 231.1 | 2.6 | 5.4 | 3.47 | 2.04 | 14.09 | 31.75 | 51.04 | 39.04 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 291.53 | 8.71 | 1.8467 / 23.8 | element 1 |
| 2 | -765.26 | 18.14 | air |  |
| 3 | 82.92 | 10.21 | 1.744 / 44.9 | element 2 |
| 4 | 325.21 | d4 | air |  |
| 5 | 242.28 | 7.98 | 1.4875 / 70.5 | element 3 |
| 6 | -216.81 | 5 | 1.62 / 36.3 | cemented, element 4 |
| 7 | 86.63 | 6.28 | air |  |
| 8 | 260.28 | 3.2 | 1.6727 / 32.2 | element 5 |
| 9 | 59.02 | 12.09 | air |  |
| 10 | -122.53 | 2.4 | 1.7283 / 28.3 | element 6 |
| 11 | 176.14 | 0.65 | air |  |
| 12 | 112.7 | 4.28 | 1.8467 / 23.8 | element 7 |
| 13 | 320.19 | d13 | air |  |
| 14 | 191.02 | 8.86 | 1.7725 / 49.6 | element 8 |
| 15 | -171.24 | d15 | air |  |
| 16 | 129.52 | 9.75 | 1.4875 / 70.5 | element 9 |
| 17 | -157.42 | 2.2 | 1.6889 / 31.2 | cemented, element 10 |
| 18 | 58.92 | 2.83 | air |  |
| 19 | 60.73 | 9.59 | 1.7725 / 49.6 | element 11 |
| 20 | 348.69 | d20 | air |  |
| 21 | -89.7 | 2.4 | 1.5481 / 45.8 | element 12 |
| 22 | 103.85 | 24.96 | air |  |
| 23 | 507.26 | 8.65 | 1.497 / 81.6 | element 13 |
| 24 | -83.23 | d24 | air |  |
| 25 | 103.47 | 5.48 | 1.8467 / 23.8 | element 14 |
| 26 | 401.61 | 5 | air |  |
| 27 | infinity | 50 | 1.5168 / 64.2 | plane plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 165.2 | mm | 0.5 | printed | Tables 5 to 7 in text.md |
| f_2 | focal length | position 2 | 231.1 | mm | 0.69 | printed | Tables 5 to 7 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 39.04 | mm | 0.2 | printed | Tables 5 to 7 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 39.04 | mm | 0.2 | printed | Tables 5 to 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focused at 20 m. Table 7 gives the space inside the first group for other distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
