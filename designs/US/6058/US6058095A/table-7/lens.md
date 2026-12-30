# Disc objective of two lenses, NA 0.87, 1.724 mm, table 7

- lens: US6058095A/table-7
- source: US6058095A
- example: Fourth Embodiment, Table 7 in text.md
- type: disc objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.724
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
- Entrance pupil diameter 3.
- Half field: 0.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.90713 | 1.572909 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | -56.67697 | 0.536935 | air | asphere |
| 3 | 1.11205 | 1.351409 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | -9.43955 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.197701 | -6.51357E-03 | -1.60952E-03 | -1.78084E-04 | -1.23607E-04 | 5.6074E-05 | -1.53752E-05 |
| 2 | -2844.414929 | 2.14002E-03 | -6.0461E-04 | 1.85228E-04 | -2.15933E-05 | 1.2064E-04 | -1.08143E-05 |
| 3 | -0.111875 | 7.34171E-03 | -1.2069E-04 | 1.56026E-02 | -3.00969E-02 | 3.673E-04 | -2.97252E-03 |
| 4 | -963.993459 | -2.55448E-02 | -2.03457E-01 | -1.90844E+00 | 5.73442E+01 | -4.7731E-15 | -1.61324E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.724 | mm | 0.0017 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 3.7674 | mm | 0.0038 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.01 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
