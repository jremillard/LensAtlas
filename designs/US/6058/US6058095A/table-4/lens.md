# Disc objective of two lenses, NA 0.80, 1.83 mm, table 4

- lens: US6058095A/table-4
- source: US6058095A
- example: First Embodiment, Table 4 in text.md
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
| 1 | 2.20755 | 1.936777 | 1.587007 / 61.3 | BACD5, stop, asphere |
| 2 | 7.47812 | 0.173619 | air | asphere |
| 3 | 1.07896 | 1.398201 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | 6.15302 | 0.2 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.113185 | -3.52973E-03 | -9.27936E-04 | -2.79329E-04 | -4.44713E-05 | -1.58207E-06 | -1.4254E-05 |
| 2 | 0.799767 | 4.02205E-03 | -1.77572E-03 | -1.69497E-03 | -1.16911E-03 | -2.6004E-04 | 3.1389E-04 |
| 3 | -0.08954 | -7.67323E-05 | 2.78212E-03 | -4.71041E-03 | -1.33615E-03 | 1.14466E-03 | -5.23864E-03 |
| 4 | -1022.95445 | 3.52446E-01 | -5.75917E-01 | 1.11774E+00 | 1.74499E+00 | 2.03429E-13 | 1.2891E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.0018 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.6974 | mm | 0.0047 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.05 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
