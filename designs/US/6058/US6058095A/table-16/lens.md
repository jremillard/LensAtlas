# Disc objective of two lenses, NA 0.85, 2.647 mm, table 16

- lens: US6058095A/table-16
- source: US6058095A
- example: Thirteenth Embodiment, Table 16 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.647
- numerical_aperture: 0.85
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with three aspheric faces. The numerical aperture
is 0.85.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.5.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.87688 | 2.571836 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 30.59199 | 0.450272 | air | asphere |
| 3 | 1.665155 | 2.046516 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | 14.89061 | 0.3 | air |  |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.101486 | -1.99167E-03 | -2.36129E-04 | -3.17683E-05 | -1.74187E-07 | -8.24255E-07 |
| 2 | 94.410598 | 1.51777E-03 | -5.07697E-05 | -6.5007E-05 | -1.78174E-05 | 4.25677E-06 |
| 3 | -0.196808 | 2.81473E-03 | 1.68084E-03 | -2.05195E-04 | 4.02182E-04 | -8.67889E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.647 | mm | 0.0026 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 6.235 | mm | 0.0062 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.02 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
