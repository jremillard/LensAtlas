# Zoom lens, 12 elements, 15.063 to 43.635 mm, f/1.8

- lens: US4653872A/embodiment-2
- source: US4653872A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.063 to 43.635
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 15.063 to 43.635 mm at f/1.8. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 5.5.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | d5 | d11 | d13 | d23 |
|---|---|---|---|---|---|---|
| 1 | 15.063 | 1.8 | 1.78 | 19.596 | 4.69 | 12.29 |
| 2 | 25.637 | 1.8 | 12.346 | 13.143 | 0.577 | 12.29 |
| 3 | 43.635 | 1.8 | 18.555 | 2.161 | 5.35 | 12.29 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 154.994 | 1 | 1.5914 / 31 | element 1 |
| 2 | 30.139 | 11 | 1.4988 / 61.5 | element 2 |
| 3 | -102.25 | 0.1 | air |  |
| 4 | 29.529 | 6 | 1.4911 / 56.6 | element 3 |
| 5 | 185.427 | d5 | air |  |
| 6 | 107.699 | 1 | 1.4988 / 61.5 | element 4 |
| 7 | 13.985 | 4 | air |  |
| 8 | -25.888 | 1 | 1.4988 / 61.5 | element 5 |
| 9 | 12.398 | 0.5 | air |  |
| 10 | 13.384 | 3 | 1.7552 / 27.6 | element 6 |
| 11 | 27.822 | d11 | air |  |
| 12 | 75.831 | 2.2 | 1.4911 / 56.6 | element 7 |
| 13 | -35.034 | d13 | air |  |
| 14 | infinity | 7.5 | 1.575 / 41.5 | element 8 |
| 15 | infinity | 5.9 | air |  |
| 16 | 10.882 | 5.2 | 1.5186 / 70.1 | element 9 |
| 17 | -66.021 | 2.13 | air |  |
| 18 | -19.171 | 4.8 | 1.5914 / 31 | element 10 |
| 19 | 9.355 | 2.45 | air |  |
| 20 | 38.769 | 4.3 | 1.4988 / 61.5 | element 11 |
| 21 | -29.73 | 0.2 | air |  |
| 22 | 14.651 | 6 | 1.4988 / 61.5 | element 12 |
| 23 | -32.052 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 12.29 | mm | 0.006 | printed | Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 12.29 | mm | 0.006 | printed | Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 12.29 | mm | 0.006 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths, 15, 26 and 45 mm, are rounded nominal values. The table gives 15.06,
  25.64 and 43.64 mm; these are used here.
- The largest image height is 5.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
