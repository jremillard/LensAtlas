# Disc objective of two lenses, NA 0.71, 2.11 mm, table 11

- lens: US6058095A/table-11
- source: US6058095A
- example: Eighth Embodiment, Table 11 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- numerical_aperture: 0.711
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with four aspheric faces. The numerical aperture is
0.71.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 3.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.46928 | 1.176806 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 316.20027 | 0.020092 | air | asphere |
| 3 | 1.33699 | 1.198996 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | 2.5898 | 0.8 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.093789 | -3.35472E-03 | 1.52884E-04 | 7.07504E-05 | 1.48633E-05 | 5.53064E-06 | -1.74217E-06 |
| 2 | 51211.981179 | 7.73695E-03 | 1.4728E-03 | 2.90309E-04 | -1.24348E-05 | -8.31848E-05 | 2.7164E-05 |
| 3 | -0.092429 | 7.06457E-04 | 2.19957E-04 | -2.0912E-03 | -4.11553E-04 | 1.3314E-03 | -1.64287E-03 |
| 4 | -8.513851 | -1.96541E-02 | -2.52808E-02 | 6.49868E-03 | 1.66035E-02 | -9.2088E-03 | 3.28621E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.0021 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 5.0304 | mm | 0.005 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A (A4) of surface 3 is printed as -.706457E-03 and taken as
  +0.706457E-03. With the printed sign the edge rays miss the focus by 3.9 µm, with the other by 0.3
  µm.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.31 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
