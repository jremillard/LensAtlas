# Zoom projection lens for a mirror chip, 27.3 to 35.6 mm

- lens: US6147812A/lens-data-2
- source: US6147812A
- example: Lens Data No. 2, in text.md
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
| 1 | 3000 | 29.738 | 3 |
| 2 | 3000 | 19.722 |  |
| 3 | 3000 | 11.934 | 3.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 127.629 | 6.6 | 1.51680 / 64.2 |  |
| 2 | -1228.955 | 0.2 | air |  |
| 3 | 107.097 | 3 | 1.67003 / 47.2 |  |
| 4 | 28.797 | 8 | air |  |
| 5 | 417.36 | 2.5 | 1.58913 / 61.3 |  |
| 6 | 34.252 | 16.9 | air |  |
| 7 | 46.073 | 7.6 | 1.80518 / 25.5 |  |
| 8 | 71.751 | d8 | air |  |
| 9 | 38.521 | 7.5 | 1.74330 / 49.2 |  |
| 10 | 321.347 | 4.1 | air |  |
| 11 | 27.528 | 7.5 | 1.67790 / 55.5 |  |
| 12 | -80.526 | 1.8 | 1.80518 / 25.5 |  |
| 13 | 33.72 | 5.4 | air |  |
| 14 | -23.066 | 1.5 | 1.74400 / 44.9 |  |
| 15 | -30.715 | 0.16 | air |  |
| 16 | -101.516 | 3.3 | 1.58913 / 61.3 | asphere |
| 17 | -27.42 | 40.84786 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | 2.64697E-06 | 2.11011E-07 | 1.19969E-09 | 1.16216E-11 |
| 17 | 0 | 2.06378E-05 | 2.23512E-07 | 4.93887E-10 | 1.66774E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.3 | mm | 0.1 | printed | table of the states |
| f_3 | focal length | position 3 | 35.6 | mm | 0.1 | printed | table of the states |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are for a screen at 3 m, as printed. The table prints the names of the lenses L11 to
  L25.
- The table prints no thickness for the last lens. 3.3 follows from the printed total lengths
  105.798 (wide) and 87.994 (long), and the printed focal lengths and image distances come out with
  it to 0.9 %.
- The F-number of the middle position is not printed. Focal lengths come out for a far object with
  the same spaces.
- The table was read by an AI from the text of the patent and traced before it was taken.
