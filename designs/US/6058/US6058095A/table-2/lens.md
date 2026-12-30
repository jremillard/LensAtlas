# Disc objective of two lenses, NA 0.85, 0.5747 mm, table 2

- lens: US6058095A/table-2
- source: US6058095A
- example: Table 2 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5747
- numerical_aperture: 0.85
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with four aspheric faces. The numerical aperture is
0.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 0.977.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.65323 | 0.471733 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | -6.89267 | 0.002068 | air | asphere |
| 3 | 0.36152 | 0.451734 | 1.494122 / 81.6 | FCD1, asphere |
| 4 | 0.90849 | 0.05 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.143186 | -2.39735E-01 | -4.09752E-01 | -2.77114E-01 | -1.67201E+00 | 3.37892E+00 | -4.05421E+01 |
| 2 | -490.930053 | 1.88677E-02 | 3.77014E-02 | -1.10654E+00 | 1.99457E+00 | -1.81894E+01 | 2.88857E+01 |
| 3 | -0.024229 | 1.52164E-01 | 2.50036E+00 | -9.16245E+00 | 3.48714E+01 | 1.46318E-04 | 2.99313E-04 |
| 4 | -192.038095 | 1.60336E+01 | -1.13006E+03 | 3.84911E+04 | -4.87143E+05 | 8.73041E-12 | 3.21727E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5747 | mm | 0.0006 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 1.2331 | mm | 0.0012 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.05 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
