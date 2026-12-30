# Zoom lens, 14 elements, 11.726 to 66.926 mm, f/1.6

- lens: US4653872A/embodiment-4
- source: US4653872A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.726 to 66.926
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nippon Kogaku K. K. from the patent "Athermalized zoom lens system". It has 14
elements with spherical surfaces only. The focal length is 11.726 to 66.926 mm at f/1.6. The table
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

| position | focal length | F-number | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|---|
| 1 | 11.726 | 1.6 | 2.785 | 36.733 | 3.419 | 14.38593 |
| 2 | 28.013 | 1.6 | 23.156 | 13.171 | 6.61 | 14.38625 |
| 3 | 66.926 | 1.6 | 35.787 | 3.733 | 3.418 | 14.38402 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.12 | 1 | 1.5914 / 31 | element 1 |
| 2 | 38.616 | 14 | 1.4911 / 56.6 | element 2 |
| 3 | -95.884 | 0.1 | air |  |
| 4 | 37.672 | 4.5 | 1.5186 / 70.1 | element 3 |
| 5 | 94.187 | d5 | air |  |
| 6 | -86.661 | 1 | 1.4911 / 56.6 | element 4 |
| 7 | 14.605 | 4.5 | air |  |
| 8 | -33.05 | 1.2 | 1.4911 / 56.6 | element 5 |
| 9 | 12.471 | 2.8 | 1.5914 / 31 | element 6 |
| 10 | 61.485 | d10 | air |  |
| 11 | -15.79 | 1 | 1.4911 / 56.6 | element 7 |
| 12 | -55.764 | d12 | air |  |
| 13 | -61.301 | 2.84 | 1.4911 / 56.6 | element 8 |
| 14 | -23.745 | 0.1 | air |  |
| 15 | 229.535 | 7.77 | 1.5014 / 56.5 | element 9 |
| 16 | -14.609 | 1 | 1.5914 / 31 | element 10 |
| 17 | -35.567 | 0.09 | air |  |
| 18 | 31.96 | 4.74 | 1.4911 / 56.6 | element 11 |
| 19 | -151.061 | 27.274 | air |  |
| 20 | 38.343 | 1 | 1.5914 / 31 | element 12 |
| 21 | 10.013 | 6.06 | 1.4911 / 56.6 | element 13 |
| 22 | -124.764 | 0.09 | air |  |
| 23 | 11.817 | 2 | 1.4911 / 56.6 | element 14 |
| 24 | 15.829 | d24 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_2 | focal length | position 2 | 28 | mm | 0.05 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths, 11.5, 28 and 69 mm, are rounded nominal values. The table gives 11.73,
  28.01 and 66.93 mm; these are used here.
- The text prints d10 at the middle position as 13.717. Two digits are exchanged: with 13.171 the
  sum of the three spaces is 42.94 as at both ends, and the image stays in place.
- The text prints the back focal distance as 5.39. The table gives 14.39 at all positions; a digit
  is lost.
- The largest image height is 5.5.
- The table was read by an AI from the text of the patent and traced before it was taken.
