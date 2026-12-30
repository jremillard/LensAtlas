# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-28
- source: US4767201A
- example: Embodiment 28 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 34.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 5
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 34.9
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
- Half field: 34.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.645 | 8.33 | 1.62041 / 60.3 | element 1 |
| 2 | 46.865 | 3.23 | air |  |
| 3 | -53.761 | 1.67 | 1.84666 / 23.9 | element 2 |
| 4 | 45.425 | 0.81 | air |  |
| 5 | 50.615 | 6.17 | 1.72825 / 28.5 | element 3 |
| 6 | -49.001 | 0.33 | air |  |
| 7 | -1752.554 | 2.67 | 1.492 / 55 | element 4 |
| 8 | -81.43 | 21.79 | air | asphere |
| 9 | -14.538 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -19.752 | 47.79 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 8 | -0.106071 | 4.95645E-04 | 2.94707E-06 | 1.98839E-08 | -3.83365E-10 | -2.6912E-12 | -1.06186E-14 | 8.33083E-17 | 2.91031E-18 |
| 9 | -0.416566 | 6.79564E-04 | 6.75223E-09 | -4.41548E-08 | -6.63263E-10 | -9.01936E-12 | -1.01266E-13 | 0 | -9.57618E-18 |
| 10 | -0.58371 | 2.76906E-03 | 1.12684E-06 | 0 | -5.81019E-10 | 0 | -8.5802E-13 | 0 | -3.54324E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 28 in text.md |
| bf | paraxial focus from the last surface |  | 47.79 | mm | 0.6 | printed | Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
