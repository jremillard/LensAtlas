# Fisheye camera lens, 3 elements, 1.01 mm, f/2.2

- lens: US9304302B2/table-2
- source: US9304302B2
- example: Table 2, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.013
- f_number: 2.2
- half_field_deg: 82.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with only three plastic lenses, all aspheric. It sees 165 degrees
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
- Half field: 82.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10 | 1.3 | 1.492 / 57.8 | element 1, asphere |
| 2 | 0.75 | 2.1 | air | asphere |
| 3 | 2.71 | 1.375 | 1.636 / 24.0 | element 2, asphere |
| 4 | -8.58 | 0.32 | air | asphere |
| 5 | infinity | 0.456 | air | stop |
| 6 | 5.2 | 2.159 | 1.532 / 55.7 | element 3, asphere |
| 7 | -1.363 | 1 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 | filter |
| 9 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -335 | -2.9E-03 | 6.7E-04 | 4.3E-05 | -6.12E-06 | -1.8E-06 | 1.7E-07 | 0 |
| 2 | -0.835 | 0 | -7.3E-02 | 0 | 1.76E-02 | 0 | -4.6E-03 | 4.9E-04 |
| 3 | 0 | 0 | -1.54E-02 | 0 | -6.55E-03 | 0 | 0 | 0 |
| 4 | 0 | 0 | -3.44E-02 | 0 | 3.1E-02 | 0 | -2.43E-02 | 7.45E-03 |
| 6 | 0 | 0 | -8.44E-02 | 0 | 6.2E-02 | 0 | -5.55E-02 | 1.7E-02 |
| 7 | -2.19 | 0 | -2.5E-02 | 0 | 8.11E-03 | 0 | -2.37E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.013 | mm | 0.00405 | printed | lens table of Table 2 in text.md |
| im | paraxial image distance from the last surface |  | 0.245 | mm | 0.039 | printed | last thickness |
| total_length | surface 1 to the image |  | 9.655 | mm | 0.01 | printed | Total Track in the table |
| f_element_1 | focal length of element 1 |  | -1.73 | mm | 0.01 | printed | column f of the table |
| f_element_2 | focal length of element 2 |  | 3.402 | mm | 0.01 | printed | column f of the table |
| f_element_3 | focal length of element 3 |  | 2.293 | mm | 0.01 | printed | column f of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
