# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-27
- source: US4767201A
- example: Embodiment 27 in text.md
- type: camera lens
- elements: 5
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

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 5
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
| 1 | 23.646 | 8.33 | 1.62041 / 60.3 | element 1 |
| 2 | 48.411 | 3.23 | air |  |
| 3 | -53.113 | 1.67 | 1.84666 / 23.9 | element 2 |
| 4 | 43.749 | 0.81 | air |  |
| 5 | 52.291 | 6.17 | 1.72825 / 28.5 | element 3 |
| 6 | -48.136 | 0.33 | air |  |
| 7 | -3793.085 | 2.67 | 1.492 / 55 | element 4, asphere |
| 8 | -88.287 | 21.79 | air |  |
| 9 | -14.473 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -19.401 | 47.88 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 7 | 4.3892e-06 | 4.69011E-04 | -1.53283E-06 | -8.96344E-09 | -4.15499E-10 | -2.50827E-12 | -4.36034E-15 | 1.85093E-16 | 4.27796E-18 |
| 9 | -0.428431 | 3.8017E-04 | 9.76514E-08 | -4.42657E-08 | -6.77506E-10 | -9.33013E-12 | -1.06698E-13 | 0 | -1.09735E-17 |
| 10 | -0.644648 | 2.88343E-03 | 9.90432E-07 | 0 | -5.81352E-10 | 0 | -8.62134E-13 | 0 | -3.56286E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 27 in text.md |
| bf | paraxial focus from the last surface |  | 47.88 | mm | 0.6 | printed | Embodiment 27 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
