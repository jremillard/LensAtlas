# Camera lens, 5 elements, 100 mm, f/4

- lens: US4767201A/embodiment-31
- source: US4767201A
- example: Embodiment 31 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 35.1
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Konishiroku Photo Industry Co., Ltd. from the patent "Wide angle lens". It has 5
elements and 3 aspheric surfaces. The focal length is 100 mm at f/4, with a half field of 35.1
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
- Half field: 35.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.38 | 8.12 | 1.60311 / 60.7 | element 1 |
| 2 | 34.791 | 3.33 | air |  |
| 3 | -64.815 | 2 | 1.84666 / 23.9 | element 2 |
| 4 | 49.204 | 0.67 | air | asphere |
| 5 | 52.157 | 2.27 | 1.492 / 55 | element 3 |
| 6 | 66.69 | 0.33 | air |  |
| 7 | 43.398 | 6.96 | 1.63636 / 35.4 | element 4 |
| 8 | -45.921 | 25.98 | air |  |
| 9 | -16.915 | 2.67 | 1.492 / 55 | element 5, asphere |
| 10 | -17.658 | 43.2 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 1.21956 | -4.026E-03 | 2.63085E-06 | 1.37595E-07 | 7.28474E-10 | -8.86419E-11 | -1.42475E-12 | -3.03952E-14 | -3.3665E-16 |
| 9 | -0.0303103 | -8.48312E-03 | 2.21494E-06 | 1.2547E-07 | -5.97302E-09 | -2.14538E-10 | -4.67757E-12 | -8.47523E-14 | -1.38487E-15 |
| 10 | -1.31433 | 3.81387E-03 | -6.17439E-06 | -1.06032E-07 | -2.77079E-09 | -2.45322E-11 | -8.06784E-12 | 7.48805E-14 | 1.04863E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 31 in text.md |
| bf | paraxial focus from the last surface |  | 43.2 | mm | 0.6 | printed | Embodiment 31 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of surface 9 is printed as "1.e9200"; 1.49200 is meant (resin, as in the neighboring
  embodiments).
- For surface 4 the printed displacement is rounded; it agrees to 3 percent.
- The aspheric terms have the powers 2 and up, also odd ones, as printed. The term of power 2
  changes the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
