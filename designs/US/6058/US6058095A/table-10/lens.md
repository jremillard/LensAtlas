# Disc objective of two lenses, NA 0.89, 2.5 mm, table 10

- lens: US6058095A/table-10
- source: US6058095A
- example: Seventh Embodiment, Table 10 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.5
- numerical_aperture: 0.89
- wavelength_um: 0.68
- reading: AI

## Description

An objective by Sony that focuses the laser of an optical disc player to a very small spot through a
disc cover only 0.1 mm thick. It has two lenses, with three aspheric faces. The numerical aperture
is 0.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 680 nm, the Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 4.45.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.78048 | 2.499596 | 1.493009 / 81.6 | FCD1, stop, asphere |
| 2 | -26.7092 | 0.368815 | air | asphere |
| 3 | 1.51391 | 2.137504 | 1.493009 / 81.6 | FCD1, asphere |
| 4 | -9 | 0.1 | air |  |
| 5 | infinity | 0.1 | 1.5769 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.217514 | -9.31418E-04 | -2.5465E-04 | 6.74176E-06 | -4.26555E-06 |
| 2 | -268.285588 | 3.70816E-03 | -2.38371E-04 | -2.49985E-04 | 5.17264E-05 |
| 3 | -0.424397 | 1.41105E-02 | 5.38826E-03 | 2.39631E-03 | -4.48922E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5 | mm | 0.0025 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 5.2551 | mm | 0.0053 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1.494122 for the glass FCD1, which belongs to 635 nm. The lens is for
  680 nm, and there the patent has 1.493009 (table 15). With 1.493009 both printed focal lengths
  follow exactly and the focus is sharp, so it is taken here.
- The term C of surface 3 is printed with a comma, 0,239631E-02.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.06 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
