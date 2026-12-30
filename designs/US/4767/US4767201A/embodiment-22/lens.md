# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-22
- source: US4767201A
- example: Embodiment 22 in text.md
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
| 1 | 23.338 | 8.33 | 1.58913 / 61 | element 1 |
| 2 | 47.542 | 3.23 | air |  |
| 3 | -63.764 | 1.67 | 1.84666 / 23.9 | element 2 |
| 4 | 60.832 | 0.81 | air |  |
| 5 | 92.977 | 2.67 | 1.492 / 55 | element 3, asphere |
| 6 | 1212.959 | 0.33 | air |  |
| 7 | 74.073 | 6.17 | 1.69895 / 30.1 | element 4 |
| 8 | -48.011 | 21.79 | air |  |
| 9 | -15.396 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -22.856 | 46.58 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 5 | -0.171074 | 4.92612E-05 | -4.88022E-06 | -2.39993E-08 | -7.78213E-10 | -7.49195E-12 | -6.60661E-14 | -5.33783E-16 | -3.81073E-18 |
| 9 | -0.225565 | -2.76275E-04 | 5.53218E-07 | -1.45347E-08 | -1.9801E-10 | -3.50886E-12 | -4.5255E-14 | 0 | -5.55003E-18 |
| 10 | -0.313835 | 2.10215E-03 | 1.53184E-06 | 0 | -3.92676E-10 | 0 | -7.08901E-13 | 0 | -3.34634E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 22 in text.md |
| bf | paraxial focus from the last surface |  | 46.58 | mm | 0.6 | printed | Embodiment 22 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The patent prints how far each aspheric surface departs from a sphere at a given height. These
  values follow from the terms to 1 percent, which confirms the terms.
- The table was read by an AI from the text of the patent and traced before it was taken.
