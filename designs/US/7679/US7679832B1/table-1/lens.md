# Projection lens, 5 elements, 4.33 mm, f/2

- lens: US7679832B1/table-1
- source: US7679832B1
- example: Table 1 in text.md
- type: projection lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2
- half_field_deg: 26.5
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Hon Hai Precision Industry Co., Ltd. from the patent "Projection lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 4.33 mm at f/2, with a half field of
26.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5, as in the Zemax file.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -90 | 1.24 | 1.53 / 55.75 | element 1, asphere |
| 2 | 4.35 | 6.84 | air | asphere |
| 3 | 55 | 1.55 | 1.61 / 26.65 | element 2, asphere |
| 4 | -18.59 | 13.52 | air | asphere |
| 5 | infinity | 5.04 | air | stop |
| 6 | 21.1 | 2.44 | 1.53 / 55.75 | element 3, asphere |
| 7 | -8.41 | 0.37 | air | asphere |
| 8 | -6.23 | 1.1 | 1.61 / 26.65 | element 4, asphere |
| 9 | 89.99 | 0.32 | air | asphere |
| 10 | 11.02 | 3.57 | 1.53 / 55.75 | element 5, asphere |
| 11 | -7.82 | 2 | air | asphere |
| 12 | infinity | 9 | 1.57 / 56.13 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 1.05 | 1.52 / 58.57 |  |
| 15 | infinity | 1.91 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.7529E-04 | -4.2864E-06 | 2.6117E-08 |
| 2 | -0.7509 | 1.6735E-05 | 1.0624E-05 | -2.001E-07 |
| 3 | -155.18 | 4.5886E-05 | -1.6573E-06 | 3.5963E-08 |
| 4 | 0.5444 | -5.5833E-05 | -1.8614E-06 | -4.0002E-11 |
| 6 | -8.0789 | 1.6792E-04 | -6.4255E-06 | -5.6195E-08 |
| 7 | -2.1242 | -5.444E-04 | 2.1355E-05 | -4.2595E-07 |
| 8 | -4.2559 | -1.2978E-03 | 3.6984E-05 | -4.9789E-07 |
| 9 | -125.51 | 2.4693E-04 | -4.3858E-06 | -2.7579E-08 |
| 10 | -13.922 | 3.4499E-04 | -6.878E-06 | 1.0388E-07 |
| 11 | -1.0226 | 9.2633E-05 | -6.0336E-07 | 8.1746E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | the lens table of Table 1 |
| bf | paraxial focus from the last surface of the table |  | 1.91 | mm | 0.00764 | printed | the lens table of Table 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US07679832-1.ZMX` from the page [projectors](https://www.lens-designs.com/projectors) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The printed focal length does not follow from the printed table, which gives 4.3851. The Zemax
  file has the same table, so the number in the patent is doubtful or rounded.
- **Doubtful values:** the table gives other values than these: `f` (calculated 4.38506), `bf`
  (calculated 1.97177). A number in the table or the printed value may be misprinted, or it is
  rounded differently.
