# Two-element lens for a simple camera, 24 mm, f/8, table 2

- lens: US5627684A/table-2
- source: US5627684A
- example: Table 2 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 8
- half_field_deg: 35.15
- wavelength_um: 0.5461
- reading: AI

## Description

A two-element lens by Kodak for a simple panoramic camera (picture 16.7 x 30 mm). The patent is
about designing it so that a small sideways shift between the two aspheric faces of one plastic lens
does little harm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 546.1 nm (e line), as printed in the notes of the table; Abbe number at the d line.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.71858 | 2.85 | 1.493777 / 57.4 | element 1, asphere |
| 2 | 9.94649 | 1.517 | air |  |
| 3 | infinity | 1.883 | air | stop |
| 4 | -5.99826 | 2.5 | 1.594949 / 30.9 | element 2, asphere |
| 5 | -6.6273 | 17.24 | air | to the image, asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.1739281 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0.7696216 | -1.173103E-03 | -2.937716E-04 | 4.321027E-05 | -4.805751E-06 | -1.248107E-06 | 4.331939E-08 | 3.983943E-08 | -3.217884E-09 |
| 5 | 0.5900456 | -1.622863E-04 | -2.936541E-05 | 9.085097E-07 | -1.776793E-07 | 1.499098E-08 | -4.056008E-10 | -7.30991E-11 | 3.466098E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.01 | printed | Table 2 in text.md |
| bf | paraxial focus from the last surface |  | 17.24 | mm | 0.01 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent like a cylinder with a radius of 120 mm, along the long side of the picture. A
  flat image is a simplification.
- The printed focal length 24.00 and image distance 17.24 follow exactly with the index at 546.1 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
