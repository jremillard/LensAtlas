# Two-element lens for a simple camera, 28 mm, f/8, table 3

- lens: US5627684A/table-3
- source: US5627684A
- example: Table 3 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28
- f_number: 8
- half_field_deg: 31.46
- wavelength_um: 0.5461
- reading: AI

## Description

A two-element lens by Kodak for a simple panoramic camera (picture 16.7 x 30 mm). The patent is
about designing it so that a small sideways shift between the two aspheric faces of one plastic lens
does little harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 546.1 nm (e line); Abbe number at the d line. For the first lens (BK10) the table prints
  only 1.498 / 67.0; 1.49960 is the catalog index of BK10 at the e line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.46 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.57522 | 3.33 | 1.4996 / 67 | element 1 |
| 2 | 12.3004 | 2.812 | air |  |
| 3 | infinity | 2.852 | air | stop |
| 4 | -6.09982 | 2.92 | 1.594949 / 30.9 | element 2, asphere |
| 5 | -7.2041 | 17.38 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | -1.35242E-03 | -1.16453E-04 | 7.68515E-06 | -1.38687E-06 | -1.52614E-08 | 0 |
| 5 | -1 | -6.65248E-04 | -4.64725E-05 | 4.76272E-06 | -4.53774E-07 | 1.95948E-08 | -3.85981E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28 | mm | 0.01 | printed | Table 3 in text.md |
| bf | paraxial focus from the last surface |  | 17.38 | mm | 0.01 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent like a cylinder with a radius of 120 mm, along the long side of the picture. A
  flat image is a simplification.
- The printed focal length 28.00 and image distance 17.38 follow exactly with the index at 546.1 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
