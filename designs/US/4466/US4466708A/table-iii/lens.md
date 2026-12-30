# Zoom lens, 12 elements, 72.2 to 193.7 mm

- lens: US4466708A/table-iii
- source: US4466708A
- example: TABLE III in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.2 to 193.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Vivitar Corporation from the patent "Zoom lens". It has 12 elements with spherical
surfaces only. The focal length is 72.2 to 193.7 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.07 behind surface 17, as printed in the patent. This is the variable one.
- Aperture: 25 mm diameter at the stop.
- Field: image heights up to 21.63.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d21 |
|---|---|---|---|---|
| 1 | 72.2 | 1.46 | 59.14 | 38.84521 |
| 2 | 135.2 | 21.38 | 29.25 | 38.64269 |
| 3 | 193.7 | 28.26 | 1.45 | 38.44813 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 117.6 | 3 | 1.785 / 26.1 | element 1 |
| 2 | 60.14 | 8.1 | 1.517 / 64.2 | element 2 |
| 3 | -343.26 | 0.1 | air |  |
| 4 | 75.57 | 6 | 1.517 / 64.2 | element 3 |
| 5 | -960 | d5 | air |  |
| 6 | -773.48 | 2 | 1.72 / 50.3 | element 4 |
| 7 | 55.15 | 3.85 | air |  |
| 8 | -78.38 | 2 | 1.743 / 49.2 | element 5 |
| 9 | 32.58 | 5.05 | 1.805 / 25.5 | element 6 |
| 10 | 219.88 | d10 | air |  |
| 11 | 45.8 | 5.1 | 1.667 / 48.3 | element 7 |
| 12 | -160 | 0.2 | air |  |
| 13 | 36.25 | 5.4 | 1.517 / 64.2 | element 8 |
| 14 | -188.96 | 1.5 | 1.805 / 25.5 | element 9 |
| 15 | 101.76 | 3.22 | air |  |
| 16 | -169.64 | 2 | 1.805 / 25.5 | element 10 |
| 17 | 270.68 | 42.53 | air |  |
| 18 | -18.37 | 2 | 1.743 / 49.2 | element 11 |
| 19 | -38.3 | 0.2 | air |  |
| 20 | 117.6 | 3.9 | 1.626 / 35.7 | element 12 |
| 21 | -76.42 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.2 | mm | 1.4500638675 | printed | TABLE III in text.md |
| f_2 | focal length | position 2 | 135.2 | mm | 1.4500638675 | printed | TABLE III in text.md |
| f_3 | focal length | position 3 | 193.7 | mm | 1.4500638675 | printed | TABLE III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text calls its tables a substantial description: the numbers are rounded. The table gives the
  focal lengths 72.0, 134.6, 192.4 (printed 72.2, 135.2, 193.7) and the lengths from the first
  surface to the image 195.6, 185.4, 164.3 (printed 195.79, 185.81, 164.89).
- A second, fixed stop of 18.3 mm stands 21.81 mm behind surface 17.
- The table was read by an AI from the text of the patent and traced before it was taken.
