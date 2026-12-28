# Miniature camera lens, 4 elements, 2.602 mm, f/2.051

- lens: US9563036B2/table-27
- source: US9563036B2
- example: Table 27, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.602
- f_number: 2.051
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.602 mm at
f/2.05, with a half field of 40.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.56137 | 0.38171 | 1.5441 / 56.06368 | element 1, stop, asphere |
| 2 | 8.67919 | 0.06127 | air | asphere |
| 3 | infinity | 0.32214 | air |  |
| 4 | -4.18777 | 0.55905 | 1.5441 / 56.06368 | element 2, asphere |
| 5 | -1.28128 | 0.18224 | air | asphere |
| 6 | -0.49776 | 0.34177 | 1.6425 / 22.45544 | element 3, asphere |
| 7 | -0.89764 | 0.03097 | air | asphere |
| 8 | 1.05854 | 0.87625 | 1.5346 / 56.04928 | element 4, asphere |
| 9 | 1.41631 | 0.40577 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.13477 |  |
| 11 | infinity | 0.51339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.706758 | -2.69167E-02 | -2.77792E-01 | 1.66898E+00 | -8.42648E+00 | 2.55814E+01 | -4.56047E+01 | 3.35356E+01 |
| 2 | 99 | -1.32998E-01 | 2.62372E-01 | -2.14319E+00 | 6.37998E+00 | -1.26431E+01 | 1.2524E+01 | -4.95913E+00 |
| 4 | 28.4329 | -3.08525E-01 | 1.32713E+00 | -9.10404E+00 | 2.90907E+01 | -5.13915E+01 | 4.32838E+01 | -1.11707E+01 |
| 5 | -1.70758 | -1.68528E-01 | -1.48439E+00 | 5.71121E+00 | -1.28499E+01 | 1.87544E+01 | -1.58331E+01 | 5.47973E+00 |
| 6 | -3.83499 | -1.1016E+00 | 1.86752E+00 | -9.76525E-01 | 1.60948E-01 | -6.70051E-01 | 7.96067E-01 | -3.65905E-01 |
| 7 | -1.24082 | -4.87334E-02 | 8.80821E-02 | 4.32119E-01 | -5.85268E-01 | 2.00849E-01 | 6.41102E-02 | -3.73888E-02 |
| 8 | -11.964 | -4.41395E-02 | -1.2209E-01 | 1.60177E-01 | -1.02654E-01 | 3.61092E-02 | -5.79879E-03 | 1.9281E-04 |
| 9 | -5.05896 | -5.77518E-02 | -2.03495E-03 | 1.42962E-02 | -8.55909E-03 | 2.27967E-03 | -2.69472E-04 | 9.06057E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.602 | mm | 0.0104 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.42296 | mm | 0.0274 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.16687 | mm | 0.0253 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.59818 | mm | 0.0208 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.21178 | mm | 0.0337 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
