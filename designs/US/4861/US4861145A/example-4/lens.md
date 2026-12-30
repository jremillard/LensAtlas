# Zoom lens, 15 elements, 36 to 131 mm, f/4.4 to 5.59

- lens: US4861145A/example-4
- source: US4861145A
- example: Example 4 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.4 to 5.59
- half_field_deg: 32.55 to 8.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small-size zoom lens of widely variable
magnification". It has 15 elements with spherical surfaces only. The focal length is 36 to 131 mm at
f/4.4 to 5.59, with a half field of 32.55 to 8.95 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 19. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 36 | 4.4 | 32.55 | 0.991 | 23.422 | 9.942 | 4.003 | 34.06 |
| 2 | 68.673 | not given | not given | 13.473 | 13.007 | 7.537 | 7.002 | 43.012 |
| 3 | 131 | 5.59 | 8.95 | 24.919 | 2.693 | 8.771 | 5.177 | 50.412 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.652 | 1.6 | 1.80518 / 25.5 | element 1 |
| 2 | 58.706 | 6.2 | 1.58913 / 61.3 | element 2 |
| 3 | -230.877 | 0.2 | air |  |
| 4 | 43.587 | 4.1 | 1.64 / 60.2 | element 3 |
| 5 | 205.503 | d5 | air |  |
| 6 | 146.648 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 16.627 | 5.6 | air |  |
| 8 | -50.249 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 51523.284 | 0.2 | air |  |
| 10 | 25.518 | 4.2 | 1.5927 / 35.5 | element 6 |
| 11 | -59.831 | 0.8 | air |  |
| 12 | -35.289 | 1.1 | 1.741 / 52.6 | element 7 |
| 13 | 23.123 | 2.7 | 1.74077 / 27.8 | element 8 |
| 14 | 128.648 | d14 | air |  |
| 15 | 51.101 | 1.9 | 1.6968 / 55.5 | element 9 |
| 16 | -256.038 | 0.2 | air |  |
| 17 | 23.855 | 3.3 | 1.713 / 53.9 | element 10 |
| 18 | 272.492 | 1.2 | air |  |
| 19 | -57.766 | 4 | 1.7552 / 27.5 | element 11 |
| 20 | 35.961 | 0.8 | air |  |
| 21 | 56.773 | 4.3 | 1.48749 / 70.4 | element 12 |
| 22 | -47.187 | d22 | air |  |
| 23 | 68.663 | 5.1 | 1.56732 / 42.8 | element 13 |
| 24 | -26.639 | 3.5 | air |  |
| 25 | -18.36 | 1.2 | 1.834 / 37.3 | element 14 |
| 26 | -45.207 | d26 | air |  |
| 27 | -16.38 | 1.6 | 1.8503 / 32.2 | element 15 |
| 28 | -19.942 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 4 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 34.06 | mm | 0.216 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 68.673 | mm | 0.275 | printed | Example 4 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.012 | mm | 0.412038 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Example 4 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 50.412 | mm | 0.786 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 23 is 68.663, the patent text has 63.663. With it all
  three printed focal lengths and all three printed back focus values follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
