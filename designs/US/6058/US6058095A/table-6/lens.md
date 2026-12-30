# Disc objective of two lenses, NA 0.87, 1.724 mm, table 6

- lens: US6058095A/table-6
- source: US6058095A
- example: Third Embodiment, Table 6 in text.md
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
| 1 | 1.90838 | 1.567111 | 1.494122 / 81.6 | FCD1, stop, asphere |
| 2 | -47.77042 | 0.535335 | air | asphere |
| 3 | 1.11174 | 1.350462 | 1.587007 / 61.3 | BACD5, asphere |
| 4 | -13.11538 | 0.1 | air | asphere |
| 5 | infinity | 0.1 | 1.533 | disc |
| 6 | infinity | 0 | air |  |

Materials are index / Abbe number. No Abbe number is printed for the disc.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.192781 | -5.84096E-03 | -1.54354E-03 | -2.24902E-04 | -1.50574E-04 | 4.99346E-05 | -1.63557E-05 |
| 2 | -1884.160827 | 2.0666E-03 | -6.14175E-04 | 6.0432E-05 | -1.57033E-04 | 6.78618E-05 | 4.97349E-05 |
| 3 | -0.121891 | 2.40825E-03 | -2.04726E-03 | 1.4361E-02 | -2.9906E-02 | 6.23946E-03 | -2.97252E-03 |
| 4 | -54.236007 | -1.16656E-01 | -1.43241E+00 | 6.55851E+00 | 7.97153E+01 | -4.7731E-15 | -1.61325E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.724 | mm | 0.0017 | printed | F in the table, text.md |
| f1 | focal length of the first lens | surfaces 1 and 2 | 3.753 | mm | 0.0038 | printed | F_1 in the table, text.md |
| image_distance | paraxial distance of the image from the last surface |  | 0 | mm | 0.001 | printed | thickness of surface s6 in the table, text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two misprints corrected in surface 3. The term C (A8) is printed as 0.143610E+01 and taken as
  0.143610E-01; the similar table 7 has 0.0156. The radius is printed as 1.1174 and taken as 1.11174
  (one digit 1 lost). With both, the focal length is the printed 1.724 and the light meets within
  0.3 µm.
- How the table was proven: both focal lengths follow, and all rays of the full aperture meet within
  0.02 µm of the axis on the printed image plane.
- The table was read by an AI from the text of the patent and traced before it was taken.
