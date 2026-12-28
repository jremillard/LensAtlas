# Miniature camera lens, 5 elements, 3.171 mm, f/2.2

- lens: US11372213B2/embodiment-4
- source: US11372213B2
- example: Embodiment 4, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.171
- f_number: 2.2
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
including five lenses of +−+− refractive powers". It has 5 elements and 10 aspheric surfaces. The
focal length is 3.171 mm at f/2.2, with a half field of 38 degrees.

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
- Half field: 37.9975 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.182 | air | stop in the patent, stop |
| 2 | 1.429 | 0.428 | 1.5439 / 55.95 | 1 in the patent, element 1, asphere |
| 3 | 5.325 | 0.036 | air | 2 in the patent, asphere |
| 4 | 3.563 | 0.23 | 1.651 / 21.49 | 3 in the patent, element 2, asphere |
| 5 | 2.107 | 0.265 | air | 4 in the patent, asphere |
| 6 | 4.725 | 0.331 | 1.651 / 21.49 | 5 in the patent, element 3, asphere |
| 7 | 2.376 | 0.114 | air | 6 in the patent, asphere |
| 8 | 25.925 | 0.808 | 1.5439 / 55.95 | 7 in the patent, element 4, asphere |
| 9 | -0.738 | 0.091 | air | 8 in the patent, asphere |
| 10 | 9.281 | 0.33 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | 0.774 | 0.43 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.5168 / 64.17 | 11 in the patent |
| 13 | infinity | 0.827 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.485696 | 4.19471E-02 | -2.05659E-02 | -7.62465E-01 | 2.81361E+00 | -4.5721E+00 | 1.85491E+00 | 1.1505E+00 |
| 3 | 36.3191 | -5.61226E-01 | 1.28032E+00 | 1.64959E+00 | -1.30579E+01 | 2.00072E+01 | -1.03387E+01 | 1.02755E+00 |
| 4 | 3.64624 | -6.85592E-01 | 1.70312E+00 | 2.61341E+00 | -1.74267E+01 | 2.57184E+01 | -1.1598E+01 | -8.34303E-01 |
| 5 | 3.024 | -2.76772E-01 | 4.80198E-01 | 3.63497E+00 | -1.45954E+01 | 2.11818E+01 | -1.12991E+01 | 2.38537E-02 |
| 6 | 20.9058 | -4.88528E-01 | 4.684E-01 | -1.60907E+00 | 8.49176E+00 | -2.03671E+01 | 2.41695E+01 | -1.1586E+01 |
| 7 | 4.36258 | -3.7005E-01 | -1.63949E-01 | 8.67336E-01 | -1.15777E+00 | 3.80671E-01 | 3.89324E-01 | -3.27186E-01 |
| 8 | -90 | 1.01583E-01 | -5.62869E-01 | 1.08332E+00 | -1.14619E+00 | 6.32621E-01 | -1.42048E-01 | -1.12563E-02 |
| 9 | -4.6877 | -3.19391E-01 | 5.24033E-01 | -7.86298E-01 | 9.60246E-01 | -7.19308E-01 | 3.11685E-01 | -5.87959E-02 |
| 10 | 3.74176 | -3.27419E-01 | 6.27707E-02 | 1.89331E-01 | -2.22939E-01 | 1.01986E-01 | -1.70194E-02 | 2.11454E-04 |
| 11 | -6.12468 | -2.2754E-01 | 1.7459E-01 | -9.32551E-02 | 3.11858E-02 | -6.38807E-03 | 7.15349E-04 | -3.44102E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.171 | mm | 0.0127 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.457 | mm | 0.0277 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.441 | mm | 0.0675 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.771 | mm | 0.0622 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.333 | mm | 0.0107 | printed | TABLE-US-00013 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.599 | mm | 0.0128 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9975 deg | 2.492 | mm | 0.0498 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
