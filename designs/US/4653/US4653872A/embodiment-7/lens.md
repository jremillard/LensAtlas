# Zoom lens, 11 elements, 14.832 to 42.962 mm, f/1.8

- lens: US4653872A/embodiment-7
- source: US4653872A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.832 to 42.962
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 11
elements with spherical surfaces only. The focal length is 14.832 to 42.962 mm at f/1.8. The table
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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d5 | d10 | d12 | d20 |
|---|---|---|---|---|---|---|
| 1 | 14.832 | 1.8 | 1.8375 | 18.6068 | 8.8983 | 13.40822 |
| 2 | 25.244 | 1.8 | 12.4237 | 12.1419 | 4.777 | 13.40826 |
| 3 | 42.962 | 1.8 | 18.6442 | 1.1399 | 9.5584 | 13.40796 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 126.5 | 1 | 1.5914 / 31 | element 1 |
| 2 | 28.37 | 10.5 | 1.4911 / 56.6 | element 2 |
| 3 | -121.659 | 0.1 | air |  |
| 4 | 30.654 | 6.3 | 1.4911 / 56.6 | element 3 |
| 5 | 473.206 | d5 | air |  |
| 6 | -627.475 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 11.685 | 4 | air |  |
| 8 | -24.512 | 1 | 1.4911 / 56.6 | element 5 |
| 9 | 11.56 | 3.5 | 1.5914 / 31 | element 6 |
| 10 | 85.329 | d10 | air |  |
| 11 | 51.959 | 2.2 | 1.4911 / 56.6 | element 7 |
| 12 | -44.546 | d12 | air |  |
| 13 | 10.854 | 5.2 | 1.4978 / 82.3 | element 8 |
| 14 | -139.132 | 2.13 | air |  |
| 15 | -21.792 | 4.8 | 1.5914 / 31 | element 9 |
| 16 | 9.605 | 2.45 | air |  |
| 17 | 34.579 | 4.3 | 1.4911 / 56.6 | element 10 |
| 18 | -29.492 | 0.2 | air |  |
| 19 | 14.981 | 6 | 1.5014 / 56.6 | element 11 |
| 20 | -32.857 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.06 | mm | 0.25 | printed | Embodiment 7 in text.md, value of the sixth embodiment |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths (15.06, 25.64, 43.63 mm) and back focal distance (13.64 mm) are those of
  the sixth embodiment, with the last lens of acryl (1.4911). In this embodiment that lens is of
  glass (1.5014) with the same shape; the focal lengths are then 1.5 % shorter and the back focal
  distance 13.41 mm.
- The largest image height is 5.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
