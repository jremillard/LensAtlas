# Disc objective of two lenses, NA 0.87, 1.15 mm, table 9

- lens: US6058095A/table-9
- source: US6058095A
- example: Sixth Embodiment, Table 9 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.15
- numerical_aperture: 0.87
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with four aspheric faces. The numerical aperture is
0.87.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.20427 | 1.079421 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 16.78714 | 0.196694 | air | asphere |
| 3 | 0.71596 | 0.877974 | 1.494122 / 81.6 | FCD1, asphere |
| 4 | -1.50236 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.15175 | -3.51418E-02 | -1.70891E-02 | -3.60726E-03 | 7.44766E-04 | -1.70337E-03 | -1.08452E-02 |
| 2 | 49.948 | 9.30169E-03 | -3.52835E-03 | -1.69634E-02 | -2.93743E-02 | -2.10303E-02 | 2.82409E-02 |
| 3 | -0.158917 | 1.27791E-01 | -2.939E-02 | 1.52007E-01 | -7.13059E-02 | -4.07821E+00 | -4.21999E-07 |
| 4 | -653.58461 | -8.7178E-01 | -1.39204E+00 | 1.424E+02 | -8.86033E+02 | 1.39585E-13 | 1.3948E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.15 | mm | 0.0011 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 2.5667 | mm | 0.0026 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term C (A8) of surface 2 is printed as +0.169634E-01 and taken as
  -0.169634E-01. With the printed sign the edge rays miss the focus by 51 µm, with the other by 0.1
  µm.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.09 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
