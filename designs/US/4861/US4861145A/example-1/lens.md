# Zoom lens, 15 elements, 36 to 131 mm, f/4.33 to 5.56

- lens: US4861145A/example-1
- source: US4861145A
- example: Example 1 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 131
- f_number: 4.33 to 5.56
- half_field_deg: 32.5 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Small-size zoom lens of widely variable
magnification". It has 15 elements with spherical surfaces only. The focal length is 36 to 131 mm at
f/4.33 to 5.56, with a half field of 32.5 to 9.1 degrees. The table gives 3 positions.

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
| 1 | 36 | 4.33 | 32.5 | 0.844 | 23.404 | 5.808 | 7.064 | 33.539 |
| 2 | 68.673 | not given | not given | 12.585 | 12.791 | 3.531 | 9.342 | 43.166 |
| 3 | 131 | 5.56 | 9.1 | 23.156 | 2.548 | 3.024 | 9.848 | 51.263 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 237.379 | 1.6 | 1.80518 / 25.5 | element 1 |
| 2 | 60.13 | 6.7 | 1.58913 / 61.3 | element 2 |
| 3 | -145.218 | 0.2 | air |  |
| 4 | 38.181 | 4.1 | 1.64 / 60.2 | element 3 |
| 5 | 109.906 | d5 | air |  |
| 6 | 99.716 | 1.2 | 1.7725 / 49.6 | element 4 |
| 7 | 16.875 | 5.6 | air |  |
| 8 | -50.155 | 1.3 | 1.7725 / 49.6 | element 5 |
| 9 | 656.049 | 0.2 | air |  |
| 10 | 25.518 | 4.2 | 1.5927 / 35.5 | element 6 |
| 11 | -59.831 | 0.8 | air |  |
| 12 | -35.009 | 1.1 | 1.7725 / 49.6 | element 7 |
| 13 | 20.273 | 2.7 | 1.74077 / 27.8 | element 8 |
| 14 | 158.762 | d14 | air |  |
| 15 | 52.227 | 1.9 | 1.6968 / 55.5 | element 9 |
| 16 | -1999.496 | 0.2 | air |  |
| 17 | 19.087 | 3.3 | 1.72 / 50.3 | element 10 |
| 18 | 106.255 | 1.2 | air |  |
| 19 | -44.144 | 4 | 1.7552 / 27.5 | element 11 |
| 20 | 34.707 | 0.8 | air |  |
| 21 | 112.149 | 4.3 | 1.5168 / 64.2 | element 12 |
| 22 | -29.261 | d22 | air |  |
| 23 | 38.873 | 5.1 | 1.56732 / 42.8 | element 13 |
| 24 | -23.429 | 2 | air |  |
| 25 | -18.39 | 1.2 | 1.834 / 37.3 | element 14 |
| 26 | -68.335 | d26 | air |  |
| 27 | -14.278 | 1.6 | 1.834 / 37.3 | element 15 |
| 28 | -19.211 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 33.539 | mm | 0.216 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 68.673 | mm | 0.275 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.166 | mm | 0.412038 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 51.263 | mm | 0.786 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 16 is -1999.496, the patent text has -19999.496. With it
  all three printed focal lengths and all three printed back focus values follow within 0.04 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
