# Fisheye camera lens, 3 elements, 1.02 mm, f/2.2

- lens: US9304302B2/table-4
- source: US9304302B2
- example: Table 4, in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.023
- f_number: 2.2
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide lens by Nidec Sankyo with only three plastic lenses, all aspheric. It sees 166 degrees
across the corners and 137 degrees across the width.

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
| 1 | 11.039 | 1.2 | 1.492 / 57.8 | element 1, asphere |
| 2 | 0.806 | 2.053 | air | asphere |
| 3 | 2.708 | 1.395 | 1.636 / 24.0 | element 2, asphere |
| 4 | -8.104 | 0.391 | air | asphere |
| 5 | infinity | 0.427 | air | stop |
| 6 | 4.548 | 1.996 | 1.532 / 55.7 | element 3, asphere |
| 7 | -1.347 | 0.8 | air | asphere |
| 8 | infinity | 0.7 | 1.517 / 64.2 | filter |
| 9 | infinity | 0.344 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -334.603 | -2.38477E-03 | 5.9182E-04 | 3.48253E-05 | -6.87715E-06 | -1.71354E-06 | 2.00284E-07 | 0 |
| 2 | -0.856061 | 0 | -3.91947E-02 | 0 | 4.58656E-03 | 0 | 1.91777E-03 | -1.75548E-04 |
| 3 | 0 | 0 | -1.45071E-02 | 0 | -6.28849E-03 | 0 | 0 | 0 |
| 4 | 0 | 0 | -3.52078E-02 | 0 | 3.31132E-02 | 0 | -2.33263E-02 | 6.49569E-03 |
| 6 | 0 | 0 | -8.9986E-02 | 0 | 6.00237E-02 | 0 | -5.31142E-02 | 1.84182E-02 |
| 7 | -2.2627 | 0 | -2.43856E-02 | 0 | 7.91212E-03 | 0 | -2.55209E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.023 | mm | 0.00409 | printed | lens table of Table 4 in text.md |
| im | paraxial image distance from the last surface |  | 0.344 | mm | 0.022 | printed | last thickness |
| total_length | surface 1 to the image |  | 9.305 | mm | 0.01 | printed | Total Track in the table |
| f_element_1 | focal length of element 1 |  | -1.84 | mm | 0.01 | printed | column f of the table |
| f_element_2 | focal length of element 2 |  | 3.362 | mm | 0.01 | printed | column f of the table |
| f_element_3 | focal length of element 3 |  | 2.216 | mm | 0.01 | printed | column f of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
