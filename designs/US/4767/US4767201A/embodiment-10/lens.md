# Camera lens, 4 elements, 100 mm, f/4

- lens: US4767201A/embodiment-10
- source: US4767201A
- example: Embodiment 10 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 4
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 36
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
- Half field: 36 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.574 | 6.47 | 1.56883 / 56.3 | element 1 |
| 2 | 97.945 | 3.23 | air |  |
| 3 | -73.212 | 1.62 | 1.80518 / 25.4 | element 2 |
| 4 | 80.62 | 6.1 | air |  |
| 5 | 76.396 | 3.87 | 1.60717 / 40.3 | element 3, asphere |
| 6 | -50.391 | 20.52 | air | asphere |
| 7 | -17.153 | 2.5 | 1.63854 / 55.4 | element 4 |
| 8 | -23.722 | 48.3 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 5 | 0 | -2.54556E-04 | -1.39147E-06 | 1.17392E-11 | 7.41638E-15 | 7.47286E-19 |
| 6 | 0 | -1.07394E-04 | 5.94152E-07 | 1.8555E-10 | 1.85067E-14 | 1.9244E-18 |
| 8 | 0 | 2.76633E-03 | 2.21084E-06 | -1.942E-09 | -1.18246E-12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 10 in text.md |
| bf | paraxial focus from the last surface |  | 48.3 | mm | 0.6 | printed | Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
