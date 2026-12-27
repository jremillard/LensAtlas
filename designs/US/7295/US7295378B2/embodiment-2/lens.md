# Camera lens, 7 elements, 77 mm

- lens: US7295378B2/embodiment-2
- source: US7295378B2
- example: Numerical Embodiment 2, TABLE-US-00003 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 77
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 7 elements
with spherical surfaces only. The focal length is 77 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -200.7662835 | 5.107982802 | 1.501725 / 62.6231 | element 1 |
| 2 | -24.93705621 | 0.970992517 | air |  |
| 3 | -25.32661748 | 3 | 1.722675 / 46.6198 | element 2 |
| 4 | -35.51958676 | 0.1 | air |  |
| 5 | -294.5874423 | 4.04713295 | 1.62027 / 60.3308 | element 3 |
| 6 | -41.95939047 | 0.367868562 | air |  |
| 7 | -36.91755391 | 3 | 1.751431 / 31.6287 | element 4 |
| 8 | -52.44897748 | 14.793 | air |  |
| 9 | -21.21358302 | 5.382872694 | 1.750626 / 32.6585 | element 5 |
| 10 | 207.9154236 | 4.444872427 | air |  |
| 11 | -579.8572366 | 9.836779951 | 1.694857 / 49.3422 | element 6 |
| 12 | -37.5057513 | 0.1 | air |  |
| 13 | -101.3591577 | 10.88658836 | 1.48749 / 70.4058 | element 7 |
| 14 | -31.56728042 | 68.9841 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 77 | mm | 0.308 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
