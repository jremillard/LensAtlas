# Laser zoom beam expander, 6 elements, 0.5 to 2 times

- lens: US5825555A/table-8
- source: US5825555A
- example: Zooming beam expander, Table 8 in text.md
- type: laser beam expander
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.68
- reading: AI

## Description

A zooming beam expander for a laser level by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Beam projecting apparatus". It has three lens groups; the first two move and change the width of
the beam from 0.5 to 2 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 680 nm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil diameter
  of 10 mm for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves parallel.

| position | d3 | d7 |
|---|---|---|
| 1 | 62.48 | 3 |
| 2 | 42.85 | 42.62 |
| 3 | 3.6 | 62.43 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.889 | 2.5 | 1.65345 / 50.9 | element 1 |
| 2 | -83.222 | 1.4 | 1.79363 / 25.4 | element 2 |
| 3 | -364.24 | d3 | air |  |
| 4 | 1312.04 | 1.4 | 1.76648 / 49.6 | element 3 |
| 5 | 56.933 | 1.5 | air |  |
| 6 | -55.384 | 1.4 | 1.76648 / 49.6 | element 4 |
| 7 | -495.164 | d7 | air |  |
| 8 | 227.439 | 2 | 1.79363 / 25.4 | element 5 |
| 9 | 68.9 | 3.5 | 1.65345 / 50.9 | element 6 |
| 10 | -99.869 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| angular_magnification_1 | angular magnification | paraxial, position 1 | 2 |  | 0.005 | printed | Zooming beam expander, Table 8 in text.md |
| angular_magnification_2 | angular magnification | paraxial, position 2 | 1 |  | 0.005 | printed | Zooming beam expander, Table 8 in text.md |
| angular_magnification_3 | angular magnification | paraxial, position 3 | 0.5 |  | 0.005 | printed | Zooming beam expander, Table 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Calculated: angular magnifications 2.0001, 1.0000 and 0.5000 in the positions 1 to 3 (inverse of
  the beam expansion); the light leaves parallel at all three.
- Indices are for 680 nm: 1.65345 (1.65844 at the d line), 1.79363 (1.80518 at the d line), 1.76648
  (1.7725 at the d line), 1.76648 (1.7725 at the d line), 1.79363 (1.80518 at the d line), 1.65345
  (1.65844 at the d line). Abbe numbers are for the d line.
- The beam in front is 10 mm wide. The width of the beam behind the lens is the width in front
  divided by the angular magnification: 5 mm, 10 mm and 20 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
