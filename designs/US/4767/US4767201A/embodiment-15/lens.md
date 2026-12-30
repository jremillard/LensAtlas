# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-15
- source: US4767201A
- example: Embodiment 15 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.6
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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.501 | 5.71 | 1.51633 / 64.1 | element 1, asphere |
| 2 | 69.875 | 2.86 | air |  |
| 3 | -72.993 | 1.43 | 1.80518 / 25.4 | element 2, asphere |
| 4 | 113.934 | 5.38 | air |  |
| 5 | 57.428 | 3.43 | 1.62004 / 36.3 | element 3 |
| 6 | -59.075 | 18.8 | air |  |
| 7 | -15.114 | 2.28 | 1.6968 / 55.5 | element 4 |
| 8 | -31.924 | 52.12 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.316046 | 6.0329E-03 | -1.84034E-05 | 7.06936E-06 | -1.28109E-07 | 1.02274E-08 | 1.41472E-10 | -4.26684E-12 | -2.6369E-13 | -8.49444E-15 |
| 3 | -0.219536 | -9.30227E-04 | 0 | 5.16582E-07 | 6.96729E-11 | 7.65852E-10 | 2.47858E-11 | 5.05066E-13 | 0 | 1.25172E-16 |
| 8 | -0.280651 | -6.32976E-03 | -2.44603E-05 | -8.09074E-06 | 7.85866E-09 | -7.82262E-09 | -3.42867E-10 | -3.4096E-11 | -3.57922E-13 | -1.26223E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 15 in text.md |
| bf | paraxial focus from the last surface |  | 52.12 | mm | 0.6 | printed | Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed displacement of surface 3 has the opposite sign of what the terms give; its size is
  the same. The terms agree with the focal length and image distance.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
