# Telephoto projection zoom 140.7 to 197.4 mm, example 3

- lens: US9348124B2/example-3
- source: US9348124B2
- example: Tables 9 to 11 in text.md
- type: projection lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Long zoom lens for projectors with three modulators, 16 elements in 7 groups and a prism. By Seiko
Epson Corporation, from the patent "Projection system and projection-type image display apparatus".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 17000 from surface 1.
- Stop: not given in the text. Use surface 20. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 19.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d13 | d15 | d17 | d24 | d28 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 140.7 | 1.9 | 7.9 | 2.33 | 7.94 | 48.25 | 45.35 | 1 | 34.02 | 0.8 | 31.12 |
| 2 | 197.4 | 2.2 | 5.6 | 2.33 | 17.74 | 38.81 | 1.57 | 21.12 | 17.02 | 41.11 | 31.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 284.75 | 6.03 | 1.8467 / 23.8 | element 1 |
| 2 | 5742.25 | 20 | air |  |
| 3 | 78.78 | 12.16 | 1.4875 / 70.5 | element 2 |
| 4 | 561.47 | 0.2 | air |  |
| 5 | 82.44 | 7.4 | 1.4875 / 70.5 | element 3 |
| 6 | 170.06 | d6 | air |  |
| 7 | 151.85 | 6.49 | 1.4875 / 70.5 | element 4 |
| 8 | 994.95 | 3 | 1.6477 / 33.8 | cemented, element 5 |
| 9 | 66.94 | d9 | air |  |
| 10 | -1210.71 | 2.9 | 1.62 / 36.3 | element 6 |
| 11 | 62.13 | 7.28 | air |  |
| 12 | -194.95 | 2.4 | 1.62 / 36.3 | element 7 |
| 13 | 117.7 | d13 | air |  |
| 14 | 131.84 | 6.34 | 1.8467 / 23.8 | element 8 |
| 15 | 947.72 | d15 | air |  |
| 16 | 550.08 | 4.52 | 1.6584 / 50.9 | element 9 |
| 17 | -424.05 | d17 | air |  |
| 18 | 217.02 | 7.33 | 1.497 / 81.6 | element 10 |
| 19 | -207.64 | 0.2 | air |  |
| 20 | 109.03 | 12.5 | 1.497 / 81.6 | element 11 |
| 21 | -96.89 | 2.5 | 1.6889 / 31.2 | cemented, element 12 |
| 22 | 64.64 | 2.87 | air |  |
| 23 | 65.3 | 7.93 | 1.744 / 44.9 | element 13 |
| 24 | 217.98 | d24 | air |  |
| 25 | -216.54 | 3.2 | 1.6727 / 32.2 | element 14 |
| 26 | 101.09 | 17.16 | air |  |
| 27 | -345.92 | 4.76 | 1.6584 / 50.9 | element 15 |
| 28 | -118.62 | d28 | air |  |
| 29 | 89.15 | 6.59 | 1.8467 / 23.8 | element 16 |
| 30 | 458.7 | 5 | air |  |
| 31 | infinity | 40 | 1.5168 / 64.2 | plane plate |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 140.7 | mm | 0.42 | printed | Tables 9 to 11 in text.md |
| f_2 | focal length | position 2 | 197.4 | mm | 0.59 | printed | Tables 9 to 11 in text.md |
| image_1 | distance of the image from the last surface | position 1 | 31.12 | mm | 0.2 | printed | Tables 9 to 11 in text.md |
| image_2 | distance of the image from the last surface | position 2 | 31.12 | mm | 0.2 | printed | Tables 9 to 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Focused at 17 m. Table 11 gives the space inside the first group for other distances.
- The table was read by an AI from the text of the patent and traced before it was taken.
