# Wide-angle lens, 3 elements, 1.12 mm, f/2.2

- lens: US9304302B2/table-3
- source: US9304302B2
- example: Table 3, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.121
- f_number: 2.2
- half_field_deg: 73.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with only three plastic lenses, all aspheric. It sees 147 degrees
across the corners and 122 degrees across the width.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 73.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.752 | 1.3 | 1.492 / 57.8 | element 1, asphere |
| 2 | 0.899 | 2.305 | air | asphere |
| 3 | 2.856 | 1.713 | 1.636 / 24.0 | element 2, asphere |
| 4 | -8.705 | 0.559 | air | asphere |
| 5 | infinity | 0.462 | air | stop |
| 6 | 5.058 | 2.24 | 1.532 / 55.7 | element 3, asphere |
| 7 | -1.501 | 1 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 | filter |
| 9 | infinity | 0.25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -350 | -2.03937E-03 | 3.51935E-04 | 1.50502E-05 | -3.86938E-06 | -7.31224E-07 | 9.66134E-08 | 0 |
| 2 | -0.868838 | 0 | -2.79163E-02 | 0 | 2.07843E-03 | 0 | 5.57007E-04 | -1.34951E-04 |
| 3 | 0 | 0 | -1.03025E-02 | 0 | -2.85853E-03 | 0 | 0 | 0 |
| 4 | 0 | 0 | -2.13424E-02 | 0 | 1.57573E-02 | 0 | -8.32999E-03 | 1.75476E-03 |
| 6 | 0 | 0 | -6.71637E-02 | 0 | 3.42116E-02 | 0 | -1.54475E-02 | -8.98185E-04 |
| 7 | -2.26282 | 0 | -1.30774E-02 | 0 | 3.8703E-03 | 0 | -1.51154E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.121 | mm | 0.00448 | printed | lens table of Table 3 in text.md |
| im | paraxial image distance from the last surface |  | 0.25 | mm | 0.023 | printed | last thickness |
| total_length | surface 1 to the image |  | 10.528 | mm | 0.01 | printed | Total Track in the table |
| f_element_1 | focal length of element 1 |  | -1.976 | mm | 0.01 | printed | column f of the table |
| f_element_2 | focal length of element 2 |  | 3.591 | mm | 0.01 | printed | column f of the table |
| f_element_3 | focal length of element 3 |  | 2.471 | mm | 0.01 | printed | column f of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
