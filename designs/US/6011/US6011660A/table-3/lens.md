# Miniature camera lens, 2 elements, 4.99 mm, f/2.03

- lens: US6011660A/table-3
- source: US6011660A
- example: Table 3 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.99
- f_number: 2.03
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A miniature camera lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens". It has 2
elements and 4 aspheric surfaces. The focal length is 4.99 mm at f/2.03, with a half field of 36.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.2 | 3 | 1.6998 / 55.2 | element 1, asphere |
| 2 | -3.556 | 0.1 | air | asphere |
| 3 | 4.146 | 2.2 | 1.51825 / 63.8 | element 2, asphere |
| 4 | 20 | 1 | air | asphere |
| 5 | infinity | 0.8 | 1.51825 / 63.8 |  |
| 6 | infinity | 3.750558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.32317E-03 | 1.82161E-06 | 4.97254E-10 | 7.96357E-13 |
| 2 | 0 | 2.09554E-03 | 3.89617E-07 | 4.12586E-10 | 9.19888E-13 |
| 3 | 0 | 3.25905E-03 | 6.74213E-07 | 9.50477E-10 | 1.72798E-12 |
| 4 | 0 | 4.57564E-03 | 5.35787E-07 | 1.02537E-09 | 1.86086E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.99 | mm | 0.03 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the table is 0.5 percent longer than printed; the other tables of the patent
  are up to 0.4 percent off too. The radii and thicknesses have few digits.
- The patent prints K = 1 for a sphere. The table below has the usual K = 0.
- The printed image distance 5.26 counts from the last lens with the plate as air of the same
  optical length; the table gives 5.277.
- The table was read by an AI from the text of the patent and traced before it was taken.
