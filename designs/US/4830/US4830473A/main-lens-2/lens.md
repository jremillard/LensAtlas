# Camera lens, 4 elements, 38 mm, f/2.8

- lens: US4830473A/main-lens-2
- source: US4830473A
- example: Main lens II (Table 2) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 38
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Rear conversion lens system". It
has 4 elements and 1 aspheric surface. The focal length is 38 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.266 | 4.6 | 1.6968 / 56.47 | element 1 |
| 2 | 27.112 | 1.65 | air |  |
| 3 | -38.243 | 1.2 | 1.6398 / 34.55 | element 2 |
| 4 | 11.108 | 1.26 | air |  |
| 5 | 20.546 | 3.7 | 1.7545 / 51.57 | element 3 |
| 6 | -20.516 | 0.15 | air |  |
| 7 | -37.813 | 1.5 | 1.4914 / 57.82 | element 4, asphere |
| 8 | -500 | 1.3 | air |  |
| 9 | infinity | 27.39697 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 7 | 0 | -7.4385E-06 | 2.071E-07 | 6.9128E-09 | 4.066E-13 | 1.5528E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 38 | mm | 0.152 | printed | Main lens II (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image distance is not printed.
- The aspheric terms have the powers 2 to 12; the first is zero.
- The table was read by an AI from the text of the patent and traced before it was taken.
