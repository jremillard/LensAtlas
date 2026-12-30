# Zoom lens with relay for an electronic camera, 14 elements, 4.7 to 6.0 mm

- lens: US5680249A/table-2
- source: US5680249A
- example: Table 2 in text.md
- type: relay lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: -5.9699 to -4.7421
- wavelength_um: 0.5876
- reading: AI

## Description

Optics by Asahi Kogaku Kogyo Kabushiki Kaisha that let a camera for film work with a small
electronic sensor. A zoom lens of 23 to 29 mm makes the picture where the film would be. A field
lens and a relay lens then copy it, five times smaller, to the sensor. The whole has a focal length
of 4.7 to 6.0 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 24. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d16 | d29 |
|---|---|---|---|---|
| 1 | -4.7421 | 23.89 | 32.09 | 0.1708448 |
| 2 | -5.9699 | 12.5 | 36.27 | 0.1710082 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 206.849 | 3.07 | 1.51633 / 64.1 | element 1 |
| 2 | -206.849 | 0.1 | air |  |
| 3 | 112.397 | 1.5 | 1.8061 / 40.9 | element 2 |
| 4 | 17.827 | 6.44 | air |  |
| 5 | 435.054 | 1.4 | 1.6968 / 55.5 | element 3 |
| 6 | 36.456 | 0.7 | air |  |
| 7 | 25.758 | 4.5 | 1.80518 / 25.4 | element 4 |
| 8 | 116.421 | d8 | air |  |
| 9 | 58.125 | 2.57 | 1.70154 / 41.2 | element 5 |
| 10 | -58.125 | 1.46 | air |  |
| 11 | 15.35 | 2.79 | 1.6968 / 55.5 | element 6 |
| 12 | 58.481 | 0.55 | air |  |
| 13 | -123.305 | 5.5 | 1.80518 / 25.4 | element 7 |
| 14 | 14.523 | 5.54 | air |  |
| 15 | 256.227 | 2.8 | 1.71299 / 53.9 | element 8 |
| 16 | -23.537 | d16 | air |  |
| 17 | 39.5 | 11.5 | 1.51633 / 64.1 | condenser lens (field lens), element 9 |
| 18 | -39.5 | 68 | air |  |
| 19 | 12.947 | 1.35 | 1.6968 / 55.5 | element 10 |
| 20 | 34.52 | 0.2 | air |  |
| 21 | 5.806 | 2.63 | 1.804 / 46.6 | element 11 |
| 22 | 86.026 | 0.8 | air |  |
| 23 | -22.27 | 0.7 | 1.80518 / 25.4 | element 12 |
| 24 | 3.537 | 1.01 | air |  |
| 25 | -36.775 | 1 | 1.5927 / 35.3 | element 13 |
| 26 | 5.044 | 3.38 | 1.883 / 40.8 | element 14 |
| 27 | -9.531 | 4.38 | air |  |
| 28 | infinity | 4.91 | 1.51633 / 64.1 | filter |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of the taking lens, surfaces 1 to 16 | position 1 | 23 | mm | 0.06 | printed | Table 2 in text.md |
| f_objective_2 | focal length of the taking lens, surfaces 1 to 16 | position 2 | 29 | mm | 0.06 | printed | Table 2 in text.md |
| f_condenser | focal length of the condenser, surfaces 17 and 18 |  | 40.25 | mm | 0.03 | printed | Table 2 in text.md |
| f_relay | focal length of the relay lens, surfaces 19 to 27 |  | 12.62 | mm | 0.03 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the whole is negative because the relay lens turns the picture round.
- The picture of the zoom lens stands on the front of the condenser lens, surface 17, to within
  0.003 mm in both positions.
- The taking lens has f/3.5, and the relay lens f/2; the sensor has a half diagonal of 3.0 mm. The
  printed magnification of the relay is 1/5; the table gives 0.21.
- The diaphragm stands behind the third element of the relay lens, surface 24. No distance is
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
