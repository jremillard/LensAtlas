# Miniature camera lens, 5 elements, 2.8 mm, f/2.38

- lens: US9411134B1/embodiment-2
- source: US9411134B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.38
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.8 mm at f/2.38, with a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.201 | 0.2 | 1.65 / 21.4 | element 1, asphere |
| 2 | 1.041 | 0.146 | air | asphere |
| 3 | infinity | -0.054 | air | stop |
| 4 | 1.929 | 0.437 | 1.544 / 55.9 | element 2, asphere |
| 5 | -2.096 | 0.03 | air | asphere |
| 6 | 4.864 | 0.24 | 1.65 / 21.4 | element 3, asphere |
| 7 | 2.777 | 0.449 | air | asphere |
| 8 | -1.081 | 0.46 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.808 | 0.03 | air | asphere |
| 10 | 1.232 | 0.759 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.361 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.7191 | 2.4356E-02 | -3.596E-01 | -8.3512E-01 | 1.8677E+00 | -2.0658E+00 | -1.5045E-01 | 8.3102E-09 |
| 2 | -3.1349 | 1.1222E-02 | -2.4664E-01 | -1.1057E+00 | 3.8822E-01 | -5.8373E-01 | -9.0052E-09 | -2.5293E-09 |
| 4 | -10.848 | 6.5947E-02 | 2.0653E-01 | -7.6138E-01 | -1.2803E-03 | 4.8181E-01 | -8.9488E-01 | -1.1628E-08 |
| 5 | -5.9976 | -2.9182E-01 | -7.1922E-02 | 2.7711E+00 | -4.654E+00 | -3.7634E+00 | 1.7717E+01 | -1.0517E+01 |
| 6 | -21.138 | -1.8494E-01 | 9.1943E-02 | 4.2805E-01 | -1.3727E+00 | 2.098E+00 | -1.5004E+00 | -1.789E-08 |
| 7 | -7.0093 | -1.4418E-02 | -2.4289E-01 | -5.1237E-01 | 1.2514E+00 | -1.2547E+00 | 1.9554E-01 | -1.6422E-02 |
| 8 | -9.5466 | -3.4265E-01 | 2.5637E+00 | -1.7745E+01 | 6.4486E+01 | -1.2838E+02 | 1.2479E+02 | -4.6165E+01 |
| 9 | -4.3462 | -2.9822E-02 | -7.6082E-02 | -4.4137E-01 | 2.6431E+00 | -4.5271E+00 | 3.2593E+00 | -8.4909E-01 |
| 10 | -10.876 | 5.2302E-02 | -7.5463E-01 | 1.4406E+00 | -1.4414E+00 | 8.3762E-01 | -2.7213E-01 | 3.7709E-02 |
| 11 | -1.1351 | -2.3153E-01 | 4.705E-02 | 3.1786E-02 | -3.2056E-02 | 1.2242E-02 | -2.348E-03 | 1.7762E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -23.92 | mm | 0.191 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.92 | mm | 0.0154 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.43 | mm | 0.0834 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.51 | mm | 0.0441 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.77 | mm | 0.0622 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -23.6842): very weak meniscus element (printed -23.92,
  calc -23.68); rounded table values.
