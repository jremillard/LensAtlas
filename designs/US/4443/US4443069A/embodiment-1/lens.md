# Camera lens, 4 elements, 100 mm, f/4

- lens: US4443069A/embodiment-1
- source: US4443069A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 31.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Compact camera lens system with a short
overall length". It has 4 elements and 2 aspheric surfaces. The focal length is 100 mm at f/4, with
a half field of 31.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent names the terms of surface 7 A₇, B₇, C₇, D₇ and those of surface 8 A₈, B₈, C₈, D₈:
  these are A4, A6, A8 and A10.

## System

- Object at infinity.
- Stop: not given. Use surface 6. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.9559 | 8.2856 | 1.6779 / 55.33 | element 1 |
| 2 | 81.9207 | 2.2857 | air |  |
| 3 | -159.8784 | 6.0441 | 1.84666 / 23.88 | element 2 |
| 4 | 49.6331 | 2.5089 | air |  |
| 5 | 63.9734 | 11.3703 | 1.69895 / 30.12 | element 3 |
| 6 | -74.569 | 14.7902 | air |  |
| 7 | -18.8537 | 5.8039 | 1.53172 / 48.9 | element 4, asphere |
| 8 | -35.4535 | 45.80759 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -1.4307E-05 | -2.6326E-08 | -3.1235E-11 | -1.3391E-12 |
| 8 | 0 | -8.9153E-06 | 2.603E-09 | -4.2677E-11 | 2.1422E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths of elements 1 to 3 and of element 4 and the telephoto ratio agree with
  the table too.
- The place of the stop is not in the table. Surface 6 is used for drawings and ray traces: there
  the light of the field meets best.
- The table was read by an AI from the text of the patent and traced before it was taken.
