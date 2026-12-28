# Miniature camera lens, 5 elements, 3.97 mm, f/2.25

- lens: US10215955B2/embodiment-8
- source: US10215955B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.97
- f_number: 2.25
- half_field_deg: 44
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
system, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.97 mm at f/2.25, with a half field of 44 degrees.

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
- Half field: 44.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.036 | 0.523 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.37 | 0.18 | air | asphere |
| 3 | infinity | 0.158 | air | stop |
| 4 | -6.213 | 0.555 | 1.544 / 56 | element 2, asphere |
| 5 | -2.236 | 0.082 | air | asphere |
| 6 | -3.784 | 0.502 | 1.65 / 21.5 | element 3, asphere |
| 7 | -24.118 | 0.768 | air | asphere |
| 8 | -5.085 | 1.179 | 1.755 / 45.6 | element 4, asphere |
| 9 | -1.382 | 0.496 | air | asphere |
| 10 | -16.578 | 0.43 | 1.584 / 28.2 | element 5, asphere |
| 11 | 1.371 | 0.8 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.048308 | 9.972E-03 | 1.944E-02 | -3.0563E-02 | 3.1645E-02 | -1.547E-02 | 0 | 0 |
| 2 | 2.8586 | 1.3411E-02 | -3.2214E-02 | 5.8355E-02 | -9.2523E-02 | 3.7013E-02 | 0 | 0 |
| 4 | -99 | -7.6763E-02 | 8.1133E-02 | -2.0987E-01 | 1.7131E-01 | -2.5944E-02 | -9.3034E-02 | 0 |
| 5 | 1.5422 | -5.0645E-02 | -3.4943E-02 | 1.4311E-01 | -3.6756E-01 | 3.2501E-01 | -1.1395E-01 | 0 |
| 6 | -1.1636 | -1.6715E-01 | 1.8886E-02 | -3.6048E-02 | -6.0721E-02 | 3.436E-02 | 0 | 0 |
| 7 | -42.93 | -7.9335E-02 | 2.282E-02 | -1.8083E-02 | 8.2992E-03 | -2.0737E-03 | 3.3375E-04 | 0 |
| 8 | -0.000000029647 | -7.064E-03 | 2.0737E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | -3.4792 | -3.5228E-02 | 5.0241E-03 | 0 | 0 | 0 | 0 | 0 |
| 10 | -7.9788 | -1.8128E-02 | -1.6801E-02 | 9.8244E-03 | -2.4593E-03 | 2.8364E-04 | -1.2274E-05 | 0 |
| 11 | -5.3853 | -3.0334E-02 | 4.8831E-03 | -3.6304E-04 | -1.6174E-05 | 3.3686E-06 | -1.0832E-07 | -8.1728E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.97 | mm | 0.0159 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.48 | mm | 0.0518 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.12 | mm | 0.049 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.97 | mm | 0.0558 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.21 | mm | 0.0177 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
