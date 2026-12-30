# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-7
- source: US4767201A
- example: Embodiment 7 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.7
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
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.967 | 9.33 | 1.6228 / 57 | element 1 |
| 2 | 73.358 | 3.33 | air |  |
| 3 | -81.702 | 2.67 | 1.84666 / 23.9 | element 2 |
| 4 | 52.896 | 3 | air |  |
| 5 | 51.17 | 5.67 | 1.5927 / 35.3 | element 3 |
| 6 | -36 | 22.2 | air | asphere |
| 7 | -16.128 | 3.33 | 1.6968 / 55.5 | element 4 |
| 8 | -20.919 | 43.18 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 3.47895E-03 | 8.4575E-06 | -2.95562E-07 | 1.52616E-09 | 8.02617E-11 | 1.37894E-12 | 1.78975E-14 | 2.02767E-16 |
| 8 | 0 | 2.56464E-03 | -5.06717E-06 | 8.33672E-07 | -2.90143E-08 | -2.33228E-10 | 1.77498E-12 | 7.08209E-13 | 1.13688E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 7 in text.md |
| bf | paraxial focus from the last surface |  | 43.18 | mm | 0.6 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
