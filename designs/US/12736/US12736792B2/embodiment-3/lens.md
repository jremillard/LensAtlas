# Camera lens, 9 elements, 21 mm

- lens: US12736792B2/embodiment-3
- source: US12736792B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 21
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC OPTICS (CHANGZHOU) CO., LTD. from the patent "Microscope objective lens". It
has 9 elements with spherical surfaces only. The focal length is 21 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -9.468 | air | stop in the patent, stop |
| 2 | -15.262 | 1.253 | 1.618 / 63.41 | 1 in the patent, element 1 |
| 3 | 21.128 | 0 | air | 2 in the patent |
| 4 | 21.128 | 1.363 | 2.0007 / 25.43 | 3 in the patent, element 2 |
| 5 | 71.236 | 7.262 | air | 4 in the patent |
| 6 | -45.197 | 15.331 | 1.883 / 40.85 | 5 in the patent, element 3 |
| 7 | -28.901 | 0.1 | air | 6 in the patent |
| 8 | -284.756 | 2.506 | 1.8501 / 30.06 | 7 in the patent, element 4 |
| 9 | 40.447 | 0 | air | 8 in the patent |
| 10 | 40.447 | 5.194 | 1.5928 / 68.34 | 9 in the patent, element 5 |
| 11 | -51.991 | 4.845 | air | 10 in the patent |
| 12 | 28.309 | 10.5 | 1.4378 / 94.52 | 11 in the patent, element 6 |
| 13 | -38.266 | 0 | air | 12 in the patent |
| 14 | -38.266 | 1 | 1.8467 / 23.79 | 13 in the patent, element 7 |
| 15 | 30.414 | 0 | air | 14 in the patent |
| 16 | 30.414 | 2.654 | 1.4565 / 90.47 | 15 in the patent, element 8 |
| 17 | -58.062 | 0.313 | air | 16 in the patent |
| 18 | 28.951 | 5.957 | 1.946 / 17.94 | 17 in the patent, element 9 |
| 19 | 144.673 | 32.725 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 21 | mm | 0.084 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
