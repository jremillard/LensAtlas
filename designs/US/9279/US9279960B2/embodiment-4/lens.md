# Miniature camera lens, 6 elements, 3.7 mm, f/2.38

- lens: US9279960B2/embodiment-4
- source: US9279960B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2.38
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile terminal". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.7 mm at f/2.38, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.03 | air | stop |
| 2 | 3.087 | 0.261 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.415 | 0.109 | air | asphere |
| 4 | 7.688 | 0.648 | 1.544 / 55.9 | element 2, asphere |
| 5 | -3.438 | 0.509 | air | asphere |
| 6 | -2.579 | 0.361 | 1.65 / 21.5 | element 3, asphere |
| 7 | -16.608 | 0.349 | air | asphere |
| 8 | -1.266 | 0.251 | 1.608 / 25.7 | element 4, asphere |
| 9 | -1.807 | 0.05 | air | asphere |
| 10 | 9.866 | 0.552 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.219 | 0.05 | air | asphere |
| 12 | 1.179 | 0.8 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.05 | 0.9 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.447 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.3664 | -8.4448E-02 | 9.6698E-02 | -5.8481E-01 | 1.2846E+00 | -1.5774E+00 | 8.2614E-01 | 0 |
| 3 | -13.891 | -1.4954E-01 | 5.147E-03 | -3.8746E-02 | -2.6886E-02 | 7.708E-02 | 8.4268E-02 | 0 |
| 4 | -1 | -1.2079E-01 | -1.0423E-03 | 5.756E-03 | -1.7873E-01 | 3.2189E-01 | -1.3286E-01 | 0 |
| 5 | 2.0176 | -1.1734E-01 | -4.2873E-02 | 9.3931E-02 | -1.9448E-01 | 1.7135E-01 | -6.0246E-02 | 0 |
| 6 | -1 | -2.5123E-01 | -1.5015E-01 | 4.5875E-01 | -5.6152E-01 | 4.5001E-01 | -1.9106E-01 | 3.3663E-02 |
| 7 | -1 | -2.7076E-02 | -2.6266E-01 | 5.7127E-01 | -5.9551E-01 | 3.2062E-01 | -9.0182E-02 | 1.1189E-02 |
| 8 | -6.1262 | -4.4943E-02 | 1.1271E-01 | -5.2082E-02 | 3.5582E-04 | -1.8934E-03 | 1.6823E-03 | 0 |
| 9 | -6.7051 | -1.5243E-01 | 1.4513E-01 | -1.51E-01 | 1.3173E-01 | -5.7782E-02 | 1.1877E-02 | -9.1711E-04 |
| 10 | 3 | 2.1919E-01 | -2.2769E-01 | 1.2617E-01 | -5.1404E-02 | 1.1922E-02 | -1.1176E-03 | 0 |
| 11 | 2.7581 | 2.3709E-01 | -1.1842E-01 | -1.3689E-03 | 2.0173E-02 | -8.635E-03 | 1.6648E-03 | -1.253E-04 |
| 12 | -1.8645 | -1.222E-01 | 6.5914E-03 | 1.0046E-02 | -3.1938E-03 | 4.4254E-04 | -3.0192E-05 | 8.1357E-07 |
| 13 | -2.6846 | -7.4698E-02 | 1.1434E-02 | 2.616E-03 | -1.3286E-03 | 2.1631E-04 | -1.6124E-05 | 4.6028E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 10.64 | mm | 0.0851 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.46 | mm | 0.0357 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.74 | mm | 0.0379 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.43 | mm | 0.0674 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.51 | mm | 0.0441 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.39 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
