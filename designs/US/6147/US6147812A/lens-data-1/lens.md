# Zoom projection lens for a mirror chip, 27.3 to 35.6 mm

- lens: US6147812A/lens-data-1
- source: US6147812A
- example: Lens Data No. 1, in text.md
- type: zoom projection lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of two groups with a long space behind it, for projectors with a chip of tiny mirrors
(DMD). The table runs from the screen to the chip. By Nittoh Kogaku and In Focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: see the table.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d8 | F-number |
|---|---|---|---|
| 1 | 3000 | 22.664 | 3 |
| 2 | 3000 | 15.164 |  |
| 3 | 3000 | 9.333 | 3.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.397 | 7.4 | 1.48749 / 70.4 |  |
| 2 | -388.514 | 0.2 | air |  |
| 3 | 85.872 | 3 | 1.62041 / 60.3 |  |
| 4 | 27.199 | 7.5 | air |  |
| 5 | 186.689 | 2.5 | 1.65844 / 50.9 |  |
| 6 | 24.165 | 14.4 | air |  |
| 7 | 33.87 | 7.7 | 1.84666 / 23.8 |  |
| 8 | 46.711 | d8 | air |  |
| 9 | 37.772 | 7.5 | 1.74950 / 35.0 |  |
| 10 | 263.808 | 1.9 | air |  |
| 11 | 29.994 | 6.7 | 1.67790 / 55.5 |  |
| 12 | -42.031 | 2.5 | 1.84666 / 23.8 |  |
| 13 | 40.226 | 8.4 | air |  |
| 14 | -580.749 | 1.5 | 1.84666 / 23.8 |  |
| 15 | -127.52 | 0.16 | air |  |
| 16 | 221.468 | 2.9 | 1.58913 / 61.3 |  |
| 17 | -80.965 | 40.89101 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 17 | 0 | 1.25238E-05 | 1.28014E-07 | -2.09841E-09 | 1.55831E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.3 | mm | 0.1 | printed | table of the states |
| f_3 | focal length | position 3 | 35.6 | mm | 0.1 | printed | table of the states |
| bf_1 | distance from the last surface to the image | position 1 | 40.892 | mm | 0.02 | printed | table of the states (Bf) |
| bf_2 | distance from the last surface to the image | position 2 | 44.504 | mm | 0.02 | printed | table of the states (Bf) |
| bf_3 | distance from the last surface to the image | position 3 | 48.165 | mm | 0.02 | printed | table of the states (Bf) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for a screen at 3 m, as printed. The table prints the names of the lenses L11 to
  L25.
- The F-number of the middle position is not printed. Focal lengths come out for a far object with
  the same spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
