# Zoom lens, 12 elements, 15.064 to 43.633 mm, f/1.8

- lens: US4653872A/embodiment-1
- source: US4653872A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.064 to 43.633
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 12
elements with spherical surfaces only. The focal length is 15.064 to 43.633 mm at f/1.8. The table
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
| 1 | 15.064 | 1.8 | 2.121 | 19.309 | 5.094 | 12.235 |
| 2 | 25.637 | 1.8 | 12.687 | 12.856 | 0.981 | 12.235 |
| 3 | 43.633 | 1.8 | 18.896 | 1.874 | 5.754 | 12.235 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 143.352 | 1 | 1.5914 / 31 | element 1 |
| 2 | 29.984 | 11 | 1.4911 / 56.6 | element 2 |
| 3 | -102.25 | 0.1 | air |  |
| 4 | 30.133 | 6 | 1.4911 / 56.6 | element 3 |
| 5 | 220.269 | d5 | air |  |
| 6 | 474.308 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 13.889 | 4 | air |  |
| 8 | -28.403 | 1 | 1.4911 / 56.6 | element 5 |
| 9 | 12.398 | 0.5 | air |  |
| 10 | 13.414 | 3 | 1.7552 / 27.6 | element 6 |
| 11 | 28.697 | d11 | air |  |
| 12 | 75.831 | 2.2 | 1.4911 / 56.6 | element 7 |
| 13 | -35.035 | d13 | air |  |
| 14 | infinity | 7.5 | 1.575 / 41.5 | element 8 |
| 15 | infinity | 5.9 | air |  |
| 16 | 11.209 | 5.2 | 1.5186 / 70.1 | element 9 |
| 17 | -55.549 | 2.13 | air |  |
| 18 | -19.228 | 4.8 | 1.5914 / 31 | element 10 |
| 19 | 9.657 | 2.45 | air |  |
| 20 | 36.745 | 4.3 | 1.4911 / 56.6 | element 11 |
| 21 | -29.73 | 0.2 | air |  |
| 22 | 14.651 | 6 | 1.4911 / 56.6 | element 12 |
| 23 | -34.011 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf_1 | paraxial focus from the last surface | position 1 | 12.235 | mm | 0.006 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 12.235 | mm | 0.006 | printed | Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 12.235 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths, 15, 26 and 45 mm, are rounded nominal values. The table gives 15.06,
  25.64 and 43.63 mm, the values that the patent prints for its sixth embodiment; these are used
  here.
- The largest image height is 5.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
