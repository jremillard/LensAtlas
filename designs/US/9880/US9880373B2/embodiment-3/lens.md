# Miniature camera lens, 5 elements, 6.29 mm, f/2.82

- lens: US9880373B2/embodiment-3
- source: US9880373B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 2.82
- half_field_deg: 25.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.29 mm at f/2.82, with a half field of 25.1 degrees.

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
- Half field: 25.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.52 | air | stop |
| 2 | 1.424 | 0.788 | 1.515 / 56.5 | element 1, asphere |
| 3 | 17.073 | 0.353 | air | asphere |
| 4 | -5.828 | 0.332 | 1.66 / 20.4 | element 2, asphere |
| 5 | 12.961 | 0.154 | air | asphere |
| 6 | 91.911 | 0.32 | 1.66 / 20.4 | element 3, asphere |
| 7 | 15.898 | 1.383 | air | asphere |
| 8 | -3.569 | 0.32 | 1.544 / 56 | element 4, asphere |
| 9 | 6.564 | 0.256 | air | asphere |
| 10 | 9.179 | 0.864 | 1.66 / 20.4 | element 5, asphere |
| 11 | 278.022 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.2954 | 5.6089E-02 | 1.0947E-02 | -6.0035E-03 | 1.2929E-02 | -5.9628E-03 | 0 | 0 |
| 3 | -41.469 | 3.9438E-02 | -3.7807E-02 | 3.1934E-02 | -2.9931E-02 | 1.1395E-02 | 0 | 0 |
| 4 | -89.586 | 4.7487E-02 | -2.3035E-01 | 5.0795E-01 | -7.5015E-01 | 6.7826E-01 | -2.6174E-01 | 0 |
| 5 | -89.917 | 3.3128E-02 | -4.1654E-01 | 3.4254E-01 | 2.5441E-01 | -5.2822E-01 | 1.6893E-01 | 0 |
| 6 | -88.785 | -5.7531E-02 | -7.0974E-02 | -1.1177E+00 | 3.317E+00 | -3.7772E+00 | 1.4099E+00 | 0 |
| 7 | -1.0004 | 8.3186E-02 | 3.6283E-02 | -2.92E-01 | 8.3032E-01 | -8.488E-01 | 2.886E-01 | 0 |
| 8 | -28.039 | -4.6352E-02 | -1.9884E-02 | 2.9701E-02 | -1.116E-02 | 2.0909E-03 | -2.0278E-04 | 8.003E-06 |
| 9 | -89.107 | 4.0723E-02 | -5.7746E-02 | 2.9319E-02 | -9.1666E-03 | 1.7828E-03 | -1.9521E-04 | 8.9677E-06 |
| 10 | -1.0193 | -4.5265E-02 | 4.2475E-02 | -2.6964E-02 | 8.0071E-03 | -1.2194E-03 | 9.571E-05 | -3.2661E-06 |
| 11 | -87.813 | -6.5168E-02 | 2.7245E-02 | -7.7641E-03 | 6.5382E-04 | 7.6614E-05 | -1.3232E-05 | 4.4645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.97 | mm | 0.0238 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -29.18 | mm | 0.233 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.37 | mm | 0.115 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
