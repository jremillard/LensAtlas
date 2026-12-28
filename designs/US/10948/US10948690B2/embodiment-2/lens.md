# Miniature camera lens, 5 elements, 6.24 mm, f/2.45

- lens: US10948690B2/embodiment-2
- source: US10948690B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.24
- f_number: 2.45
- half_field_deg: 22.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.24 mm at f/2.45, with a half field of 22.4 degrees.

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
- Half field: 22.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.503 | air | stop |
| 2 | 1.692 | 0.923 | 1.534 / 55.9 | element 1, asphere |
| 3 | -2.614 | 0.069 | air | asphere |
| 4 | -2.058 | 0.529 | 1.683 / 18.6 | element 2, asphere |
| 5 | -2.2 | 0.051 | air | asphere |
| 6 | -3.324 | 0.224 | 1.56 / 40 | element 3, asphere |
| 7 | 2.17 | 0.19 | air | asphere |
| 8 | infinity | 0.154 | air |  |
| 9 | 3.304 | 0.263 | 1.552 / 49 | element 4, asphere |
| 10 | 3.756 | 1.712 | air | asphere |
| 11 | -6.921 | 0.581 | 1.544 / 56 | element 5, asphere |
| 12 | 31.055 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.407 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30251 | -1.0791E-04 | 1.8478E-02 | -5.0027E-02 | 7.0378E-02 | -5.9201E-02 | 2.6416E-02 | -5.2784E-03 |
| 3 | -12.975 | 1.9213E-01 | -4.1944E-01 | 6.5314E-01 | -6.6832E-01 | 4.2679E-01 | -1.5425E-01 | 2.3426E-02 |
| 4 | -2.6068 | 3.173E-01 | -6.4205E-01 | 1.049E+00 | -1.1291E+00 | 7.5349E-01 | -2.7881E-01 | 4.3198E-02 |
| 5 | 1.7207 | 4.6131E-01 | -9.8814E-01 | 2.239E+00 | -3.2768E+00 | 2.8568E+00 | -1.3002E+00 | 2.3369E-01 |
| 6 | 5.9803 | 2.7503E-01 | -4.3171E-01 | 1.3773E+00 | -2.6416E+00 | 2.8404E+00 | -1.5205E+00 | 3.2752E-01 |
| 7 | -18.158 | -1.0048E-01 | 5.5221E-01 | -1.0497E+00 | 8.1317E-01 | 3.2721E-01 | -1.0381E+00 | 5.7613E-01 |
| 9 | -79.206 | -1.1502E-01 | -5.8954E-01 | 1.7186E+00 | -3.2046E+00 | 3.3637E+00 | -1.833E+00 | 4.0394E-01 |
| 10 | -42.907 | -1.2659E-01 | -2.205E-02 | 1.0338E-01 | -5.5349E-02 | -4.8929E-02 | 1.2638E-01 | -5.8884E-02 |
| 11 | -90 | -1.552E-01 | 1.2573E-01 | -1.3569E-01 | 1.0625E-01 | -5.5363E-02 | 1.8347E-02 | -3.5211E-03 |
| 12 | 90 | -1.4015E-01 | 1.1503E-01 | -1.1589E-01 | 8.2306E-02 | -3.9509E-02 | 1.2503E-02 | -2.4961E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 3.3752E-04 | 1.1176E-05 |
| 12 | 2.8442E-04 | -1.401E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.24 | mm | 0.025 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.08 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 90.4 | mm | 0.723 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 41.17 | mm | 0.329 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.35 | mm | 0.0828 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element2` (calculated 91.2075): printed f2=90.40 is very sensitive for this
  weak element (table gives 91.21, rounding of radii/indices).
