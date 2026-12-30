# Zoom lens, 6 elements, 15.3 to 29.6 mm, f/2.86 to 4.49

- lens: US4993814A/embodiment-19
- source: US4993814A
- example: Embodiment 19 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.3 to 29.6
- f_number: 2.86 to 4.49
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 6 elements
with spherical surfaces only. The focal length is 15.3 to 29.6 mm at f/2.86 to 4.49. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d5 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 15.3 | 2.86 | 10.07 | 11.234 | 0.01 | 12.73591 |
| 2 | 19 | 3.16 | 5.504 | 8.664 | 2.58 | 12.73618 |
| 3 | 29.6 | 4.49 | 2.3 | 1.3 | 9.944 | 12.73641 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.867 | 1.6 | 1.7725 / 49.77 | element 1 |
| 2 | 10.473 | 2.6 | air |  |
| 3 | 11.618 | 2.8 | 1.80518 | element 2 |
| 4 | 15.479 | d4 | air |  |
| 5 | infinity | d5 | air | stop |
| 6 | 13.06 | 3.5 | 1.781 | element 3 |
| 7 | -27.744 | 1.9 | air |  |
| 8 | -12.825 | 2.8 | 1.7552 | element 4 |
| 9 | 13.053 | 1.4 | air |  |
| 10 | 32.512 | 3.1 | 1.7725 | element 5 |
| 11 | -15.311 | d11 | air |  |
| 12 | infinity | 15.168 | 1.5168 | element 6 |
| 13 | infinity | d13 | air | to the image |

Materials are the refractive index / Abbe number, where printed.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.3 | mm | 0.0612 | printed | Embodiment 19 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Embodiment 19 in text.md |
| f_3 | focal length | position 3 | 29.6 | mm | 0.118 | printed | Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
