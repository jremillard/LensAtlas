# Disc objective of two lenses, NA 0.71, 0.704 mm, table 12

- lens: US6058095A/table-12
- source: US6058095A
- example: Ninth Embodiment, Table 12 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.704
- numerical_aperture: 0.71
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
- Entrance pupil diameter 1.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9594 | 0.292788 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | 2.80442 | 0 | air | asphere |
| 3 | 0.46942 | 0.407387 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | 5.03874 | 0.3 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.230993 | -6.7862E-02 | 1.40833E-01 | 3.48581E-02 | -1.49134E+00 | -3.27087E+00 | 9.54103E-02 |
| 2 | -7.470389 | 1.64931E-01 | 1.66114E-01 | 5.79542E-01 | -7.4767E+00 | -4.17068E+01 | 1.70241E+02 |
| 3 | -0.133476 | -1.22398E-01 | -2.54028E-01 | -3.63976E+00 | -2.53712E+01 | 8.28936E+00 | -5.15431E+02 |
| 4 | -1188.332634 | 4.54966E-01 | 3.04699E-01 | -6.32742E+01 | 4.7711E+02 | -5.84725E+02 | -2.95638E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.704 | mm | 0.0007 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 2.8041 | mm | 0.0028 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the index 1.5769 for the disc, which in the other tables belongs to 680 nm. This
  lens is for 635 nm, where the patent has 1.533. With 1.533 the focus is on the printed plane
  within 0.2 µm, with 1.5769 only within 1.8 µm, so 1.533 is taken here.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.19 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
