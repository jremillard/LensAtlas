# Disc objective of two lenses, NA 0.80, 1.83 mm, table 1

- lens: US6058095A/table-1
- source: US6058095A
- example: Table 1 in text.md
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
| 1 | 2.41728 | 1.920128 | 1.727 / 40.5 | 731.405, stop, asphere |
| 2 | 6.10659 | 0.381566 | air | asphere |
| 3 | 1.135 | 1.268447 | 1.727 / 40.5 | 731.405, asphere |
| 4 | 2.22598 | 0.2 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.098342 | -3.35213E-03 | -6.12803E-04 | -1.67781E-04 | -7.8669E-05 | 1.45905E-05 | -1.03594E-05 |
| 2 | -5.574578 | 2.66412E-03 | -1.6085E-03 | -1.52011E-03 | -1.83517E-03 | 2.75197E-04 | 2.58063E-04 |
| 3 | -0.113115 | 5.64267E-03 | -2.39467E-03 | 5.3698E-03 | -1.39509E-02 | -8.31405E-03 | 1.94854E-03 |
| 4 | -34.597713 | -1.72244E-01 | 3.17741E-01 | 5.43683E+00 | -2.95791E+01 | 1.27036E-16 | 9.51503E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.0018 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.5136 | mm | 0.0045 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.22 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
