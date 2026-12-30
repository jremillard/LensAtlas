# Two-element lens for a simple camera, 24 mm, f/8, table 1

- lens: US5627684A/table-1
- source: US5627684A
- example: Table 1 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24
- f_number: 8
- half_field_deg: 35.84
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
- Half field: 35.84 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.27207 | 2.85 | 1.493777 / 57.4 | element 1, asphere |
| 2 | 7.73653 | 1.7 | air | asphere |
| 3 | infinity | 1.764 | air | stop |
| 4 | -7.93827 | 2 | 1.493777 / 57.4 | element 2 |
| 5 | -5.37793 | 21.12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.9855269 | 2.975986E-04 | -1.802293E-05 | 5.067433E-06 | -2.582161E-07 | -5.338952E-09 | 7.213138E-10 | 3.634665E-11 | -2.374518E-12 |
| 2 | 2.5571032 | 1.026159E-03 | 2.197372E-04 | -3.899092E-05 | 5.965716E-07 | 1.958292E-06 | -2.254705E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24 | mm | 0.01 | printed | Table 1 in text.md |
| bf | paraxial focus from the last surface |  | 21.12 | mm | 0.01 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The film is bent like a cylinder with a radius of 90 mm, along the long side of the picture. A
  flat image is a simplification.
- The printed focal length 24.00 and image distance 21.12 follow exactly with the index at 546.1 nm.
- The table was read by an AI from the text of the patent and traced before it was taken.
