# Miniature camera lens, 4 elements, 3.34 mm, f/2.06

- lens: US9995908B2/embodiment-5
- source: US9995908B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.34
- f_number: 2.06
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 3.34 mm at f/2.06, with a half field of 39.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.201 | air | stop |
| 2 | 1.527 | 0.74 | 1.518 / 63.5 | element 1, asphere |
| 3 | 18.546 | 0.391 | air | asphere |
| 4 | -2.318 | 0.321 | 1.671 / 19.5 | element 2, asphere |
| 5 | infinity | 0.178 | air | asphere |
| 6 | 1.941 | 0.474 | 1.559 / 40.4 | element 3, asphere |
| 7 | -24.033 | 0.496 | air | asphere |
| 8 | 1.802 | 0.487 | 1.534 / 55.9 | element 4, asphere |
| 9 | 1.06 | 0.5 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.327 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3083 | -1.9923E-02 | 3.7249E-01 | -1.552E+00 | 3.0641E+00 | -3.0551E+00 | 1.1559E+00 | 0 |
| 3 | -90 | -1.4658E-01 | 2.6546E-01 | -1.2529E+00 | 2.2012E+00 | -1.8188E+00 | 5.6725E-01 | 0 |
| 4 | -39.648 | -7.7968E-01 | 1.5653E+00 | -3.2015E+00 | 5.3399E+00 | -4.4747E+00 | 1.4006E+00 | 0 |
| 5 | 0 | -5.0746E-01 | 3.6296E-01 | 6.1118E-01 | -1.515E+00 | 1.6395E+00 | -6.4596E-01 | 0 |
| 6 | -6.647 | -9.014E-02 | -2.5773E-01 | 5.9348E-01 | -5.893E-01 | 3.1511E-01 | -8.9499E-02 | 1.0701E-02 |
| 7 | -90 | 1.081E-01 | -3.7194E-01 | 4.5725E-01 | -2.9282E-01 | 1.0528E-01 | -2.0374E-02 | 1.6402E-03 |
| 8 | -1.6941 | -3.5259E-01 | 2.0333E-02 | 1.0704E-01 | -5.6292E-02 | 1.293E-02 | -1.4522E-03 | 6.4737E-05 |
| 9 | -3.256 | -2.0605E-01 | 8.8284E-02 | -2.3042E-02 | 2.6756E-03 | 1.3946E-04 | -6.135E-05 | 3.8925E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.34 | mm | 0.0134 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.17 | mm | 0.0254 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.24 | mm | 0.0499 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
