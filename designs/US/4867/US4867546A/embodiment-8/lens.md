# Endoscope objective, 7 elements, 1 mm

- lens: US4867546A/embodiment-8
- source: US4867546A
- example: Embodiment 8 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 58.001
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for an
endoscope". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 58.001 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 58.001 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.1623 | 0.7273 | 1.49109 / 57 | element 1, asphere |
| 2 | 1.6598 | 1.251 | air |  |
| 3 | 19.6061 | 1.1736 | 1.788 / 47.43 | element 2 |
| 4 | 1.9317 | 1.0628 | air |  |
| 5 | infinity | 0.1119 | air | stop |
| 6 | 14.1042 | 1.2096 | 1.58913 / 60.97 | element 3 |
| 7 | -2.9033 | 0.6212 | air |  |
| 8 | -17.7424 | 1.1115 | 1.58913 / 60.97 | element 4 |
| 9 | -3.1102 | 0.1372 | air |  |
| 10 | 6.4185 | 2.1674 | 1.618 / 63.38 | element 5 |
| 11 | -2.284 | 0.2467 | 1.84666 / 23.9 | element 6 |
| 12 | -8.1806 | 0.6832 | air |  |
| 13 | 2.5389 | 2.505 | 1.49109 / 57 | element 7, asphere |
| 14 | infinity | -0.04680429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 7.9514E-03 | 0 |
| 13 | 0 | -2.6623E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
