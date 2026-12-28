# Miniature camera lens, 4 elements, 3.657 mm, f/2.46

- lens: US8520321B2/example-3
- source: US8520321B2
- example: Working Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.657
- f_number: 2.46
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.657 mm at f/2.46.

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
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.84752 | 0.8 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -2.42745 | 0.04 | air | 2 in the patent, asphere |
| 4 | -4.3553 | 0.388 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 3.29994 | 0.53 | air | 4 in the patent, asphere |
| 6 | -3.93086 | 0.82 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -1.06343 | 0.206 | air | 6 in the patent, asphere |
| 8 | 8.56568 | 0.51 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 1.01004 | 0.24 | air | 8 in the patent, asphere |
| 10 | infinity | 0.1 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.869 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.005609 | 0 | -2.7849E-02 | 0 | -5.0689E-02 | 0 | 2.8226E-02 | 0 |
| 3 | 0.54111 | 0 | -2.0683E-02 | 0 | 1.94E-04 | 0 | 2.8007E-02 | 0 |
| 4 | -0.85431 | 6.411E-03 | -2.4307E-02 | 3.414E-03 | 2.3079E-02 | 4.8185E-02 | 7.2155E-02 | -5.763E-02 |
| 5 | 0.252443 | 8.936E-03 | -1.2991E-02 | 5.6166E-02 | -2.4641E-02 | -3.1944E-02 | 4.9117E-02 | 3.7717E-02 |
| 6 | 3.75366 | 8.549E-03 | 5.8853E-02 | -7.4201E-02 | 1.0338E-02 | 8.411E-03 | 3.24E-04 | 7.54E-04 |
| 7 | -3.80011 | -3.088E-03 | -6.1287E-02 | 8.7873E-02 | -1.21231E-01 | 6.8991E-02 | -1.886E-03 | 1.2512E-02 |
| 8 | -10 | -4.3975E-02 | -1.6083E-01 | 7.2926E-02 | -1.1581E-02 | 1.6032E-02 | 4.46E-04 | -5.081E-03 |
| 9 | -6.04043 | 1.8812E-02 | -2.11968E-01 | 1.66538E-01 | -4.3507E-02 | -1.1207E-02 | 8.63E-03 | -1.615E-03 |

| surface | A10 | A12 | A16 | A18 |
|---|---|---|---|---|
| 2 | -7.7274E-02 | 2.393E-03 | 0 | 0 |
| 3 | -6.7556E-02 | 6.471E-03 | 9.588E-03 | -9.119E-03 |
| 4 | -1.5334E-02 | 0 | 0 | 0 |
| 5 | -2.3595E-02 | 0 | 0 | 0 |
| 6 | -1.0722E-02 | 0 | 0 | 0 |
| 7 | -9.196E-03 | 0 | 0 | 0 |
| 8 | 1.12E-03 | 0 | 0 | 0 |
| 9 | 6.6E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.657 | mm | 0.0146 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.091 | mm | 0.0167 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.971 | mm | 0.0238 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.469 | mm | 0.0198 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.921 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `f_element2` (calculated -2.99987): table 11 f2 matches an index of 1.62 for
  lens 2, while the prescription prints 1.614, which gives -3.000.
