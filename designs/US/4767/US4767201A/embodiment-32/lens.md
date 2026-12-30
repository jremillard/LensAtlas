# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-32
- source: US4767201A
- example: Embodiment 32 in text.md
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
| 1 | 24.255 | 7.68 | 1.60311 / 60.7 | element 1 |
| 2 | 41.928 | 3.33 | air |  |
| 3 | -67.703 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 63.787 | 0.67 | air |  |
| 5 | 57.957 | 2.4 | 1.492 / 55 | element 3, asphere |
| 6 | 126.241 | 0.33 | air |  |
| 7 | 43.362 | 6.46 | 1.63636 / 3.5 | element 4 |
| 8 | -44.918 | 25.61 | air |  |
| 9 | -16.909 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -17.652 | 43.74 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -1.04606 | -3.71564E-03 | -8.24299E-06 | 0 | -5.76765E-09 | 0 | -1.10664E-12 | 0 | -1.69979E-16 |
| 9 | -0.0303103 | -8.48593E-03 | 2.21714E-06 | 1.25637E-07 | -5.98291E-09 | -2.14965E-10 | -4.68841E-12 | -8.49769E-14 | -1.389E-15 |
| 10 | -1.31433 | 3.81513E-03 | -6.18052E-06 | -1.06172E-07 | -2.77537E-09 | -2.4581E-11 | -8.08655E-12 | 7.5079E-14 | 1.05176E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 32 in text.md |
| bf | paraxial focus from the last surface |  | 43.74 | mm | 0.6 | printed | Embodiment 32 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed displacement of surface 5 has the opposite sign of what the terms give; its size is
  the same. The terms agree with the focal length and image distance.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
