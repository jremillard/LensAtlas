# Zoom lens, 14 elements, 12.9 mm, f/1.4

- lens: US4490017A/example-2
- source: US4490017A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.9
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "High-speed zoom lens". It has 14
elements with spherical surfaces only. The focal length is 12.9 mm at f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 139.993 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 52.2 | 7.98 | 1.62041 / 60.3 | element 2 |
| 3 | -296.968 | 0.1 | air |  |
| 4 | 47.4 | 5.34 | 1.713 / 53.8 | element 3 |
| 5 | 169.296 | 1.97 | air |  |
| 6 | 297.3 | 1.2 | 1.67 / 57.3 | element 4 |
| 7 | 16.9 | 4.5 | air |  |
| 8 | -52.445 | 1.2 | 1.7725 / 49.7 | element 5 |
| 9 | 25.815 | 1.63 | air |  |
| 10 | 27.625 | 3.12 | 1.84666 / 23.9 | element 6 |
| 11 | 1141.732 | 31.75 | air |  |
| 12 | -30.186 | 1.2 | 1.618 / 63.4 | element 7 |
| 13 | -199.745 | 9.02 | air |  |
| 14 | 84.817 | 4.59 | 1.6968 / 55.5 | element 8 |
| 15 | -49.138 | 0.1 | air |  |
| 16 | 44 | 3.3 | 1.713 / 53.8 | element 9 |
| 17 | -800 | 0.1 | air |  |
| 18 | 24.75 | 2.83 | 1.7725 / 49.7 | element 10 |
| 19 | 54.61 | 3.14 | air |  |
| 20 | -68 | 1.2 | 1.84666 / 23.9 | element 11 |
| 21 | 56.177 | 0.9 | air |  |
| 22 | 23.205 | 7.32 | 1.58913 / 61 | element 12 |
| 23 | -174.75 | 0.14 | air |  |
| 24 | 20.698 | 1.5 | 1.84666 / 23.9 | element 13 |
| 25 | 10.71 | 9.66 | air |  |
| 26 | 19.31 | 2.88 | 1.66892 / 45 | element 14 |
| 27 | 260 | 13.57642 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.9 | mm | 0.0516 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- One misprint of the patent text is corrected here: the radius of surface 3 is -296.968, the patent
  text has 296.968. With this sign the printed ratio of the focal length of the front group to that
  of the lens (5.15) follows.
- The calculated focal length is 12.80 mm, 0.8 % less than the printed 12.9 mm. The printed ratios
  of the focal lengths (5.15 for surfaces 1 to 5, 1.56 for surfaces 6 to 11) follow exactly with
  12.80.
- The patent prints the spaces for the shortest focal length only. The longest is 73 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
