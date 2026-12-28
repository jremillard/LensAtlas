# Miniature camera lens, 5 elements, 3.26 mm, f/2.4

- lens: US9116325B2/example-5
- source: US9116325B2
- example: Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.26
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Imaging lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3.26 mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.584 | 0.46 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -26.6 | 0.09 | air | asphere |
| 4 | 2.584 | 0.23 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 1.171 | 0.29 | air | asphere |
| 6 | 3.877 | 0.46 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -100 | 0.42 | air | asphere |
| 8 | -2.441 | 0.55 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -0.854 | 0.16 | air | asphere |
| 10 | -100 | 0.52 | 1.5447 / 56.2 | element 5, asphere |
| 11 | 1.037 | 0.55 | air | asphere |
| 12 | infinity | 0.11 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.298399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.4626 | 4.5262E-03 | -2.3344E-02 | 9.4489E-02 | -1.6927E-02 | 0 |
| 3 | 28.218 | 5.9211E-02 | 3.309E-02 | 1.1297E-01 | 0 | 0 |
| 4 | -22.401 | -7.5719E-02 | 1.7672E-01 | -9.0738E-02 | 0 | 0 |
| 5 | -2.8112 | -1.3406E-01 | 3.8027E-01 | -3.8075E-01 | 1.6039E-01 | 0 |
| 6 | 7.6546 | -3.5377E-02 | -3.9113E-02 | 8.8318E-02 | -3.0666E-02 | 0 |
| 7 | -30 | 7.3346E-03 | -1.9396E-02 | -4.2205E-02 | 2.4064E-02 | 2.3689E-02 |
| 8 | -29.729 | -1.9297E-01 | 3.0092E-01 | -2.1363E-01 | 4.0735E-02 | 7.0424E-03 |
| 9 | -4.0894 | -2.0443E-01 | 2.2485E-01 | -5.7643E-02 | 0 | 0 |
| 10 | 30 | -1.2286E-01 | 6.0396E-02 | -1.041E-02 | 5.6099E-04 | 0 |
| 11 | -7.6986 | -7.9815E-02 | 2.2668E-02 | -4.8968E-03 | 4.1456E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.26 | mm | 0.013 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.3 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.285 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
