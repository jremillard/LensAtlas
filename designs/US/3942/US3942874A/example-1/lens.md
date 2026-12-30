# Zoom lens, 6 elements, 1 to 1.216 mm, f/1.3

- lens: US3942874A/example-1
- source: US3942874A
- example: Example I in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.216
- f_number: 1.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Karl Vockenhuber and Raimund Hauser from the patent "Pancratic wide-angle objective".
It has 6 elements with spherical surfaces only. The focal length is 1 to 1.216 mm at f/1.3. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d2 | d4 | d12 |
|---|---|---|---|---|
| 1 | 1 | 5.53 | 0.014 | 0.7483326 |
| 2 | 1.087 | 5.102 | 0.443 | 0.7571305 |
| 3 | 1.216 | 4.516 | 1.029 | 0.7783217 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.072 | 0.229 | 1.658 / 50.9 | element 1 |
| 2 | 1.972 | d2 | air |  |
| 3 | 8.596 | 0.457 | 1.589 / 61.3 | element 2 |
| 4 | -4.856 | d4 | air |  |
| 5 | 2.137 | 0.372 | 1.589 / 61.3 | element 3 |
| 6 | 14.894 | 0.014 | air |  |
| 7 | 1.425 | 0.5 | 1.589 / 61.3 | element 4 |
| 8 | infinity | 0.104 | air |  |
| 9 | -5.597 | 0.643 | 1.785 / 25.8 | element 5 |
| 10 | 0.768 | 0.121 | air |  |
| 11 | 4.705 | 0.286 | 1.691 / 54.7 | element 6 |
| 12 | -1.364 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0072 | printed | Example I in text.md |
| f_2 | focal length | position 2 | 1.087 | mm | 0.0072 | printed | Example I in text.md |
| f_3 | focal length | position 3 | 1.216 | mm | 0.0072 | printed | Example I in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the image diagonal 2y' = 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
