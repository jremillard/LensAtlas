# Zoom lens, 11 elements, 15.06 to 43.63 mm, f/1.8

- lens: US4653872A/embodiment-6
- source: US4653872A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.06 to 43.63
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 15.06 to 43.63 mm at f/1.8. The table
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

| position | focal length | F-number | d5 | d10 | d12 | d20 |
|---|---|---|---|---|---|---|
| 1 | 15.06 | 1.8 | 1.8375 | 18.6068 | 8.8983 | 13.64 |
| 2 | 25.64 | 1.8 | 12.4237 | 12.1419 | 4.777 | 13.64 |
| 3 | 43.63 | 1.8 | 18.6442 | 1.1399 | 9.5584 | 13.64 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.5 | 1 | 1.5914 / 31 | element 1 |
| 2 | 28.37 | 10.5 | 1.4911 / 56.6 | element 2 |
| 3 | -121.659 | 0.1 | air |  |
| 4 | 30.654 | 6.3 | 1.4911 / 56.6 | element 3 |
| 5 | 473.205 | d5 | air |  |
| 6 | -627.475 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 11.685 | 4 | air |  |
| 8 | -24.512 | 1 | 1.4911 / 56.6 | element 5 |
| 9 | 11.559 | 3.5 | 1.5914 / 31 | element 6 |
| 10 | 85.329 | d10 | air |  |
| 11 | 51.959 | 2.2 | 1.4911 / 56.6 | element 7 |
| 12 | -44.546 | d12 | air |  |
| 13 | 10.854 | 5.2 | 1.4978 / 82.3 | element 8 |
| 14 | -139.132 | 2.13 | air |  |
| 15 | -21.792 | 4.8 | 1.5914 / 31 | element 9 |
| 16 | 9.605 | 2.45 | air |  |
| 17 | 34.579 | 4.3 | 1.4911 / 56.6 | element 10 |
| 18 | -29.492 | 0.2 | air |  |
| 19 | 14.981 | 6 | 1.4911 / 56.6 | element 11 |
| 20 | -32.857 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.06 | mm | 0.0602 | printed | Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 13.64 | mm | 0.09036 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 25.64 | mm | 0.103 | printed | Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.64 | mm | 0.15384 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 43.63 | mm | 0.175 | printed | Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 13.64 | mm | 0.26178 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints the thickness of surface 13 as 11.3. It is read as 5.2, as in the first and
  seventh embodiment: only then do the printed focal lengths and the back focal distance follow.
- The largest image height is 5.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
