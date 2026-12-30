# Disc objective of two lenses, NA 0.91, 1.65 mm, table 13

- lens: US6058095A/table-13
- source: US6058095A
- example: Tenth Embodiment, Table 13 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- numerical_aperture: 0.909
- wavelength_um: 0.635
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with four aspheric faces. The numerical aperture is
0.91.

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
| 1 | 1.97265 | 1.666846 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 101.83827 | 0.438961 | air | asphere |
| 3 | 1.1174 | 1.513776 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | -1.09291 | 0.05 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.136564 | -1.02065E-02 | -1.05703E-03 | -2.05627E-04 | -1.02022E-04 | -1.67207E-05 | -8.47017E-06 |
| 2 | 3327.21508 | 2.37871E-04 | -1.06925E-03 | -5.09674E-04 | -4.31489E-04 | 1.66565E-04 | 8.43038E-06 |
| 3 | -0.065262 | 3.29554E-02 | -1.47812E-02 | 2.99582E-02 | -1.65416E-02 | -1.6177E-02 | 1.77083E-02 |
| 4 | -860.033414 | 5.40356E-01 | 6.90883E+00 | 4.45748E+02 | -1.00405E+04 | 8.42897E-22 | -1.49771E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0016 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 4.0487 | mm | 0.004 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.1 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
