# Zoom lens, 10 elements, 4.63 to 13.2 mm, f/2.1 to 2.8

- lens: US5912771A/embodiment-1
- source: US5912771A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 13.2
- f_number: 2.1 to 2.8
- half_field_deg: 28.9 to 10.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens system". It has 10
elements with spherical surfaces only. The focal length is 4.63 to 13.2 mm at f/2.1 to 2.8, with a
half field of 28.9 to 10.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d20 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 2.1 | 28.9 | 1.5 | 11.89 | 1.89 | -0.001656254 |
| 2 | 8 | 2.4 | 17.3 | 6.1 | 5.69 | 3.49 | 0.001598527 |
| 3 | 13.2 | 2.8 | 10.7 | 7.94 | 1.17 | 6.17 | 0.00342627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.614 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 13.652 | 0.8 | air |  |
| 3 | 15.401 | 2.64 | 1.6968 / 55.5 | element 2 |
| 4 | 128.99 | d4 | air |  |
| 5 | 12.905 | 1 | 1.7725 / 49.6 | element 3 |
| 6 | 4.329 | 2.14 | air |  |
| 7 | -16.464 | 0.9 | 1.7725 / 49.6 | element 4 |
| 8 | 22.618 | 0.19 | air |  |
| 9 | 9.504 | 1.47 | 1.84666 / 23.8 | element 5 |
| 10 | 32.729 | d10 | air |  |
| 11 | infinity | 0.85 | air | stop |
| 12 | 28.017 | 1.56 | 1.804 / 46.6 | element 6 |
| 13 | -21.797 | 0.1 | air |  |
| 14 | 7.476 | 2.32 | 1.6779 / 55.3 | element 7 |
| 15 | -20.492 | 1 | 1.84666 / 23.8 | element 8 |
| 16 | 15.606 | 1.14 | air |  |
| 17 | 7.94 | 2 | 1.80518 / 25.4 | element 9 |
| 18 | 4.059 | 0.81 | air |  |
| 19 | 6.678 | 3 | 1.7725 / 49.6 | element 10 |
| 20 | 1804.5 | d20 | air |  |
| 21 | infinity | 3.3 | 1.51823 / 59 | filter or cover plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8 | mm | 0.032 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.2 | mm | 0.0528 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the last surface, the end of the glass plate. The space in front of the plate
  changes between the positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
