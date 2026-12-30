# Disc objective of two lenses, NA 0.80, 1.83 mm, table 5

- lens: US6058095A/table-5
- source: US6058095A
- example: Second Embodiment, Table 5 in text.md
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
| 1 | 2.15182 | 2.085603 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 8.28264 | 0.311261 | air | asphere |
| 3 | 1.08326 | 1.436933 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | -4.03999 | 0.2 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.133331 | -3.96302E-03 | -1.36579E-03 | -2.69158E-04 | -1.40877E-05 | 1.30101E-06 | -1.48648E-05 |
| 2 | -3.211588 | 3.07942E-03 | -1.69672E-03 | -1.52057E-03 | -7.10548E-04 | -1.65963E-04 | 2.61243E-04 |
| 3 | -0.090747 | -9.3393E-04 | -4.05559E-03 | -6.06131E-03 | -4.97401E-03 | -3.18784E-03 | -7.84888E-03 |
| 4 | -1932.30073 | 1.80398E-01 | -2.49506E-01 | -3.92373E-01 | 2.45165E+00 | 2.03472E-13 | 1.24909E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.0018 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 5.2884 | mm | 0.0053 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.05 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
