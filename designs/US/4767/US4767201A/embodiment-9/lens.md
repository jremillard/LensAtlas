# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-9
- source: US4767201A
- example: Embodiment 9 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.8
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
- Half field: 35.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.634 | 6.47 | 1.56883 / 56.3 | element 1 |
| 2 | 102.309 | 3.23 | air |  |
| 3 | -76.314 | 1.62 | 1.80518 / 25.4 | element 2 |
| 4 | 80.929 | 6.1 | air | asphere |
| 5 | 75.546 | 3.87 | 1.60717 / 40.3 | element 3 |
| 6 | -50.333 | 20.52 | air | asphere |
| 7 | -17.2 | 2.5 | 1.63854 / 55.4 | element 4 |
| 8 | -24.098 | 48.39 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 4 | 0 | 8.69939E-04 | 1.38421E-06 | 2.8595E-09 | 4.72626E-14 | -3.15977E-17 |
| 6 | 0 | -3.97745E-04 | 4.86804E-07 | -2.78992E-09 | -4.10665E-13 | -4.31447E-17 |
| 8 | 0 | 2.67076E-03 | 1.84476E-06 | -9.06308E-10 | 1.58951E-13 | -6.0622E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 9 in text.md |
| bf | paraxial focus from the last surface |  | 48.39 | mm | 0.6 | printed | Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surface is numbered 9 in the table; there are eight.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
