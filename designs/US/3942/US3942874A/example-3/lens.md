# Zoom lens, 6 elements, 1 to 1.216 mm, f/1.3

- lens: US3942874A/example-3
- source: US3942874A
- example: Example III in text.md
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
| 1 | 1 | 5.452 | 0.05 | 0.7271974 |
| 2 | 1.102 | 4.956 | 0.547 | 0.7372668 |
| 3 | 1.216 | 4.459 | 1.043 | 0.7547974 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.048 | 0.255 | 1.589 / 51.4 | element 1 |
| 2 | 2.107 | d2 | air |  |
| 3 | 5.226 | 0.454 | 1.589 / 61.3 | element 2 |
| 4 | -7.48 | d4 | air |  |
| 5 | 2.282 | 0.369 | 1.589 / 61.3 | element 3 |
| 6 | 31.295 | 0.014 | air |  |
| 7 | 1.412 | 0.496 | 1.589 / 61.3 | element 4 |
| 8 | infinity | 0.099 | air |  |
| 9 | -5.555 | 0.638 | 1.785 / 26.1 | element 5 |
| 10 | 0.755 | 0.135 | air |  |
| 11 | 3.444 | 0.284 | 1.691 / 54.7 | element 6 |
| 12 | -1.376 | d12 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.0072 | printed | Example III in text.md |
| f_2 | focal length | position 2 | 1.102 | mm | 0.0072 | printed | Example III in text.md |
| f_3 | focal length | position 3 | 1.216 | mm | 0.0072 | printed | Example III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: the patent prints the image diagonal 2y' = 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
