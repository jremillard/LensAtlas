# Zoom lens, 5 elements, 6.45928 to 12.8783 mm, f/4 to 4.9

- lens: US6124987A/table-7
- source: US6124987A
- example: Example 3, table 7
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 6.45928 to 12.8783
- f_number: 4 to 4.9
- half_field_deg: 31.7 to 17.3
- wavelength_um: 0.5876
- reading: AI

## Description

A short zoom lens for a small image sensor, by Fuji, with 3 aspheric surfaces. A negative group in
front and a positive group behind move for zooming; the last lens alone moves for focusing.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | focal length | F-number | half field (deg) | d4 | d9 | d11 | bf |
|---|---|---|---|---|---|---|---|---|
| 1 | infinity | 6.45928 | 4 | 31.7 | 19.6841 | 3.98109 | 1 | 0.890002 |
| 2 | infinity | not given | not given | not given | 10.09022 | 3.98109 | 2.69982 | 0.886134 |
| 3 | infinity | 12.8783 | 4.9 | 17.3 | 3.59805 | 3.98109 | 4.99317 | 0.878809 |
| 4 | 500 | not given | not given | not given | 19.6841 | 3.84235 | 1.13806 | 0.890204 |
| 5 | 500 | not given | not given | not given | 10.09022 | 3.7587 | 2.92151 | 0.886591 |
| 6 | 500 | not given | not given | not given | 3.59805 | 3.61528 | 5.35863 | 0.879369 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 69.80119 | 1 | 1.8042 / 46.5 | element 1, asphere |
| 2 | 8.4934 | 2.410246 | air |  |
| 3 | 11.56729 | 2.054898 | 1.84666 / 23.8 | element 2 |
| 4 | 16.96132 | d4 | air |  |
| 5 | infinity | 0.2 | air | stop |
| 6 | 4.38995 | 4.971531 | 1.691196 / 53.22 | element 3, asphere |
| 7 | -15.84793 | 0.400921 | air | asphere |
| 8 | -7.99712 | 1 | 1.84666 / 23.8 | element 4 |
| 9 | 7.06382 | d9 | air |  |
| 10 | 11.16281 | 2.198045 | 1.765872 / 43.47 | element 5 |
| 11 | -65.67787 | d11 | air |  |
| 12 | infinity | 2.3 | 1.516 / 64.1 | glass plate |
| 13 | infinity | bf | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.073232 | 5.38199E-05 | 1.36522E-07 | -3.4815E-11 | 1.90786E-12 |
| 6 | 0.308006 | -5.82135E-04 | 2.35505E-05 | -9.53787E-06 | 5.26313E-07 |
| 7 | -1.707609 | 3.81186E-03 | 4.75326E-04 | -4.03714E-05 | 1.27667E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.45928 | mm | 0.0258371099 | printed | text of example 3 |
| f_3 | focal length | position 3 | 12.8783 | mm | 0.0515130178 | printed | text of example 3 |
| f_g1 | focal length, front group, surfaces 1 to 4 |  | -18.3057 | mm | 0.1464455406 | printed | text of example 3 |
| f_g2 | focal length, rear group, surfaces 5 to 11, position 1 | position 1 | 11.3878 | mm | 0.0911021158 | printed | text of example 3 |
| f_e5 | focal length, element 5, surfaces 10 to 11 |  | 12.5464 | mm | 0.1003711382 | printed | text of example 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The formula of the aspheres is printed with 1 - K. In table 1 the numbers only bring the rays
  together as 1 + K, the usual form: K is taken as printed.
- Positions 1 to 3 are for an object at infinity, positions 4 to 6 for an object 500 mm from the
  lens (table 9). The patent prints no focal length for the middle position.
- The focal length of the last lens comes out 0.5 % longer than printed; the other focal lengths
  agree better.
- Table 8 names the second row of the aspheric terms E. It is B, the term of the sixth power, as in
  the other tables.
- The table was read by an AI from the text of the patent and traced before it was taken.
