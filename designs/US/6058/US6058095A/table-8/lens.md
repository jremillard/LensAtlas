# Disc objective of two lenses, NA 0.80, 1.83 mm, table 8

- lens: US6058095A/table-8
- source: US6058095A
- example: Fifth Embodiment, Table 8 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- numerical_aperture: 0.8
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with four aspheric faces. The numerical aperture is
0.80.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 2.928.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.41517 | 1.922989 | 1.691156 / 53.2 | 694.532, stop, asphere |
| 2 | 7.1501 | 0.437551 | air | asphere |
| 3 | 1.14341 | 1.283909 | 1.691156 / 53.2 | 694.532, asphere |
| 4 | 4.2013 | 0.2 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.110174 | -3.78893E-03 | -5.41195E-04 | -9.60116E-05 | -3.86475E-05 | 2.80669E-05 | -4.34129E-06 |
| 2 | -4.435096 | 3.33331E-03 | -5.12249E-04 | -2.06223E-04 | -4.96133E-04 | 6.63443E-04 | 2.1113E-04 |
| 3 | -0.094861 | 8.72481E-03 | -1.49417E-03 | 5.00504E-04 | -1.41032E-02 | -1.17889E-02 | -6.82353E-03 |
| 4 | -85.005628 | -1.61969E-01 | -7.02663E-01 | -8.14707E+00 | 5.49823E+01 | 3.186E-17 | -3.15831E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.0018 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.5256 | mm | 0.0045 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term E (A12) of surface 4 is printed as "0.3186&8E - 16" and read as 0.3186E-16. Its value
  does not matter: at the edge of the light it moves the surface by less than 1E-20 mm.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.06 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
