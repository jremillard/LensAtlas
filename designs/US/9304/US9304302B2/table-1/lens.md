# Fisheye camera lens, 3 elements, 1.12 mm, f/2.2

- lens: US9304302B2/table-1
- source: US9304302B2
- example: Table 1, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.117
- f_number: 2.2
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with only three plastic lenses, all aspheric. It sees 166 degrees
across the corners and 136 degrees across the width.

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
- Half field: 83 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.1 | 1.4 | 1.492 / 57.8 | element 1, asphere |
| 2 | 0.831 | 1.93 | air | asphere |
| 3 | 2.71 | 1.375 | 1.636 / 24.0 | element 2, asphere |
| 4 | -8.58 | 0.32 | air | asphere |
| 5 | infinity | 0.47 | air | stop |
| 6 | 5.2 | 2.14 | 1.532 / 55.7 | element 3, asphere |
| 7 | -1.363 | 1 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 | filter |
| 9 | infinity | 0.255 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -333 | -2.36E-03 | 6E-04 | 3.27E-05 | -6.65E-06 | -1.7E-06 | 1.98E-07 | 0 |
| 2 | -0.855 | 0 | -3.68E-02 | 0 | 5E-03 | 0 | 1.9E-03 | -2.19E-04 |
| 3 | 0 | 0 | -1.54E-02 | 0 | -6.55E-03 | 0 | 0 | 0 |
| 4 | 0 | 0 | -3.44E-02 | 0 | 3.1E-02 | 0 | -2.43E-02 | 7.45E-03 |
| 6 | 0 | 0 | -8.44E-02 | 0 | 6.2E-02 | 0 | -5.55E-02 | 1.7E-02 |
| 7 | -2.19 | 0 | -2.5E-02 | 0 | 8.11E-03 | 0 | -2.37E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.117 | mm | 0.00447 | printed | lens table of Table 1 in text.md |
| im | paraxial image distance from the last surface |  | 0.255 | mm | 0.024 | printed | last thickness |
| total_length | surface 1 to the image |  | 9.59 | mm | 0.01 | printed | Total Track in the table |
| f_element_1 | focal length of element 1 |  | -1.913 | mm | 0.01 | printed | column f of the table |
| f_element_2 | focal length of element 2 |  | 3.402 | mm | 0.01 | printed | column f of the table |
| f_element_3 | focal length of element 3 |  | 2.291 | mm | 0.01 | printed | column f of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
