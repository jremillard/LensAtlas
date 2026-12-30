# Zoom lens, 13 elements, 77.25 to 193 mm, f/3.6 to 4.61

- lens: US4729643A/example-2
- source: US4729643A
- example: Example 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 77.25 to 193
- f_number: 3.6 to 4.61
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Tokina Optical Co., Ltd. from the patent "Telephoto zoom lens system for camera". It
has 13 elements with spherical surfaces only. The focal length is 77.25 to 193 mm at f/3.6 to 4.61.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d10 | d22 |
|---|---|---|---|---|---|
| 1 | 77.25 | 3.6 | 3.924 | 23.305 | 43.272 |
| 2 | 127.92 | not given | 22.021 | 12.415 | 47.161 |
| 3 | 193 | 4.61 | 26.117 | 3.361 | 63.216 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.802 | 4.6 | 1.51742 / 52.4 | element 1 |
| 2 | 130.896 | 0.3 | air |  |
| 3 | 78.152 | 1 | 1.80518 / 25.4 | element 2 |
| 4 | 43.134 | 5.8 | 1.5168 / 64.2 | element 3 |
| 5 | 457.905 | d5 | air |  |
| 6 | -96.922 | 1 | 1.6968 / 55.5 | element 4 |
| 7 | 25.5 | 4.1 | 1.80518 / 25.4 | element 5 |
| 8 | 76.588 | 3.5 | air |  |
| 9 | -54.646 | 1 | 1.60311 / 60.7 | element 6 |
| 10 | 79.923 | d10 | air |  |
| 11 | -249.862 | 3.6 | 1.48749 / 70.1 | element 7 |
| 12 | -36.934 | 0.3 | air |  |
| 13 | 35.257 | 6.8 | 1.48749 / 70.1 | element 8 |
| 14 | -49.715 | 1 | 1.80518 / 25.4 | element 9 |
| 15 | -1681.074 | 0.3 | air |  |
| 16 | 38.821 | 3 | 1.48749 / 70.1 | element 10 |
| 17 | 104.753 | 18.5 | air |  |
| 18 | 89.722 | 5 | 1.51454 / 54.7 | element 11 |
| 19 | -47.73 | 6 | air |  |
| 20 | -26 | 1 | 1.7859 / 44.2 | element 12 |
| 21 | 23.028 | 3 | 1.72825 / 28.5 | element 13 |
| 22 | -807.706 | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.25 | mm | 0.309 | printed | Example 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 43.272 | mm | 0.4635 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 127.92 | mm | 0.512 | printed | Example 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 47.161 | mm | 0.76752 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 193 | mm | 0.772 | printed | Example 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 63.216 | mm | 1.158 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance of the middle position is not printed; it is calculated.
- The stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
