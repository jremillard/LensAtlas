# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-11
- source: US4767201A
- example: Embodiment 11 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.317 | 8.33 | 1.60311 / 60.7 | element 1, asphere |
| 2 | 54.926 | 3.24 | air |  |
| 3 | -53.996 | 1.62 | 1.84666 / 23.9 | element 2, asphere |
| 4 | 93.997 | 3.64 | air |  |
| 5 | 72.903 | 6.33 | 1.62004 / 36.3 | element 3 |
| 6 | -48.558 | 21.79 | air |  |
| 7 | -17.232 | 2.59 | 1.51633 / 64.1 | element 4 |
| 8 | -28.06 | 45.88 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.0208874 | 5.04143E-05 | 0 | -3.18772E-08 | -1.31991E-09 | -2.03248E-12 | 2.46655E-13 | 6.24844E-15 | 1.12941E-16 | 1.81086E-18 |
| 3 | -0.0249709 | 3.32366E-03 | 0 | -6.76348E-07 | -1.71935E-07 | 3.60669E-09 | 1.45611E-10 | 3.31067E-12 | 6.56682E-14 | 1.26619E-15 |
| 8 | -1.11373 | 9.91453E-04 | -5.21808E-06 | -5.26807E-06 | -2.10519E-07 | 7.66812E-10 | 4.91284E-11 | -1.09041E-11 | -1.40019E-13 | -7.26174E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 11 in text.md |
| bf | paraxial focus from the last surface |  | 45.88 | mm | 0.6 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
