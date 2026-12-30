# Telephoto projection zoom 149.2 to 209.1 mm, example 1

- lens: US9348124B2/example-1
- source: US9348124B2
- example: Tables 1 to 3 in text.md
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

- Object at a distance of 18000 from surface 1.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 19.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 | d20 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 149.2 | 1.84 | 7.4 | 2.41 | 13.78 | 40.29 | 1 | 5.92 | 0.8 | 26.02 |
| 2 | 209.1 | 2.38 | 5.3 | 2.41 | 11.8 | 1 | 22.83 | 7.42 | 18.74 | 26.02 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 188.35 | 10.16 | 1.8467 / 23.8 | element 1 |
| 2 | -3630.92 | 15.8 | air |  |
| 3 | 77.5 | 10.32 | 1.4875 / 70.5 | element 2 |
| 4 | 221.73 | d4 | air |  |
| 5 | 146.94 | 9.46 | 1.4875 / 70.5 | element 3 |
| 6 | -322.32 | 3.2 | 1.5481 / 45.8 | cemented, element 4 |
| 7 | 68.65 | d7 | air |  |
| 8 | -395.12 | 2.4 | 1.6727 / 32.2 | element 5 |
| 9 | 89.88 | 20.93 | air |  |
| 10 | -124.23 | 2.8 | 1.7847 / 25.7 | element 6 |
| 11 | -349.58 | d11 | air |  |
| 12 | 143.55 | 9.45 | 1.741 / 52.6 | element 7 |
| 13 | -178.3 | d13 | air |  |
| 14 | 169.34 | 5.8 | 1.713 / 53.9 | element 8 |
| 15 | -1060.92 | 0.2 | air |  |
| 16 | 100.06 | 10.57 | 1.4875 / 70.5 | element 9 |
| 17 | -113.68 | 2.4 | 1.6727 / 32.2 | cemented, element 10 |
| 18 | 42.6 | 4.98 | air |  |
| 19 | 43.58 | 14.57 | 1.7725 / 49.6 | element 11 |
| 20 | 146.55 | d20 | air |  |
| 21 | -221.51 | 2.3 | 1.6034 / 38 | element 12 |
| 22 | 51.1 | 45.27 | air |  |
| 23 | -81.96 | 5.27 | 1.5317 / 48.8 | element 13 |
| 24 | -57 | d24 | air |  |
| 25 | 88.17 | 7.14 | 1.8467 / 23.8 | element 14 |
| 26 | 7446.86 | 5 | air |  |
| 27 | infinity | 40 | 1.5168 / 64.2 | plane plate |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 149.2 | mm | 0.45 | printed | Tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 209.1 | mm | 0.63 | printed | Tables 1 to 3 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 26.02 | mm | 0.2 | printed | Tables 1 to 3 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 26.02 | mm | 0.2 | printed | Tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focused at 18 m. Table 3 gives the space inside the first group for other distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
