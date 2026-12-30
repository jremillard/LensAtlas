# Zoom lens with relay for an electronic camera, 15 elements, 4.9 to 6.1 mm

- lens: US5680249A/table-1
- source: US5680249A
- example: Table 1 in text.md
- type: relay lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: -6.1586 to -4.892
- wavelength_um: 0.5876
- reading: AI

## Description

Optics by Asahi Kogaku Kogyo Kabushiki Kaisha that let a camera for film work with a small
electronic sensor. A zoom lens of 23 to 29 mm makes the picture where the film would be. A field
lens and a relay lens then copy it, five times smaller, to the sensor. The whole has a focal length
of 4.9 to 6.2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 24. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 3.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d16 | d31 |
|---|---|---|---|---|
| 1 | -4.892 | 23.89 | 32.09 | 0.005485465 |
| 2 | -6.1586 | 12.5 | 36.27 | 0.005659351 |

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
| 18 | -39.5 | 66 | air |  |
| 19 | 11.306 | 1.65 | 1.6968 / 55.5 | element 10 |
| 20 | 1800 | 0.2 | air |  |
| 21 | 5.637 | 2.03 | 1.6968 / 55.5 | element 11 |
| 22 | 31.12 | 0.8 | air |  |
| 23 | 134.792 | 1.05 | 1.80518 / 25.4 | element 12 |
| 24 | 3.6 | 2.13 | air |  |
| 25 | -5 | 1 | 1.5927 / 35.3 | element 13 |
| 26 | 36.169 | 2.09 | 1.883 / 40.8 | element 14 |
| 27 | -8.327 | 0.2 | air |  |
| 28 | 12.107 | 1.53 | 1.804 / 46.6 | element 15 |
| 29 | -102.957 | 3.2 | air |  |
| 30 | infinity | 4.91 | 1.51633 / 64.1 | filter |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective_1 | focal length of the taking lens, surfaces 1 to 16 | position 1 | 23 | mm | 0.06 | printed | Table 1 in text.md |
| f_objective_2 | focal length of the taking lens, surfaces 1 to 16 | position 2 | 29 | mm | 0.06 | printed | Table 1 in text.md |
| f_condenser | focal length of the condenser, surfaces 17 and 18 |  | 40.25 | mm | 0.03 | printed | Table 1 in text.md |
| f_relay | focal length of the relay lens, surfaces 19 to 29 |  | 13.29 | mm | 0.03 | printed | Table 1 in text.md |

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
