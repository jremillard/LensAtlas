# Miniature camera lens, 4 elements, 2.602 mm, f/1.6

- lens: US9563036B2/table-23
- source: US9563036B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 2.602
- f_number: 1.6
- half_field_deg: 40.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 2.602 mm at
f/1.6, with a half field of 40.7 degrees.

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
| 1 | 1.71292 | 0.38171 | 1.5441 / 56.06368 | element 1, stop, asphere |
| 2 | -82.93521 | 0.06127 | air | asphere |
| 3 | infinity | 0.32214 | air |  |
| 4 | -2.99453 | 0.55905 | 1.5441 / 56.06368 | element 2, asphere |
| 5 | -1.2841 | 0.18224 | air | asphere |
| 6 | -0.49647 | 0.34177 | 1.6425 / 22.45544 | element 3, asphere |
| 7 | -0.88152 | 0.03097 | air | asphere |
| 8 | 1.05292 | 0.87625 | 1.5346 / 56.04928 | element 4, asphere |
| 9 | 1.39616 | 0.40577 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.13477 |  |
| 11 | infinity | 0.51339 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.809736 | 3.11337E-04 | -4.23221E-01 | 1.99682E+00 | -8.98568E+00 | 2.55814E+01 | -4.56047E+01 | 3.35356E+01 |
| 2 | 99 | -1.47267E-01 | 2.05335E-01 | -2.29326E+00 | 6.67714E+00 | -1.26431E+01 | 1.2524E+01 | -4.95913E+00 |
| 4 | 13.8546 | -2.45721E-01 | 1.11283E+00 | -7.97159E+00 | 2.67059E+01 | -4.895E+01 | 4.32986E+01 | -1.11707E+01 |
| 5 | -4.78421 | -2.55177E-01 | -1.35694E+00 | 5.61291E+00 | -1.27982E+01 | 1.83626E+01 | -1.54412E+01 | 5.47973E+00 |
| 6 | -3.91527 | -1.04737E+00 | 1.91291E+00 | -1.03818E+00 | 8.28666E-02 | -7.2063E-01 | 8.84894E-01 | -3.65905E-01 |
| 7 | -1.53405 | -8.42553E-02 | 1.14144E-01 | 4.85341E-01 | -5.78511E-01 | 1.37111E-01 | 8.58529E-02 | -3.73888E-02 |
| 8 | -11.964 | -3.47164E-02 | -1.11575E-01 | 1.5589E-01 | -1.02888E-01 | 3.67156E-02 | -6.0956E-03 | 1.9281E-04 |
| 9 | -5.3086 | -5.45854E-02 | -3.54359E-03 | 1.43811E-02 | -8.50527E-03 | 2.28063E-03 | -2.76813E-04 | 9.06057E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.6019 | mm | 0.0104 | printed | TABLE-US-00023 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.07935 | mm | 0.0246 | printed | TABLE-US-00023 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.69227 | mm | 0.0295 | printed | TABLE-US-00023 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.69561 | mm | 0.0216 | printed | TABLE-US-00023 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.22234 | mm | 0.0338 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- Rays near the edge of the pupil do not reach the focus with the printed numbers and F-number. A
  number may be misprinted in the patent.
