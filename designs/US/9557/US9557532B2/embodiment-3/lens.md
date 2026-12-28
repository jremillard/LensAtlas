# Miniature camera lens, 6 elements, 4.14 mm, f/2.3

- lens: US9557532B2/embodiment-3
- source: US9557532B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.14
- f_number: 2.3
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.14 mm at f/2.3, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.338 | air | stop |
| 2 | 1.413 | 0.414 | 1.544 / 55.9 | element 1, asphere |
| 3 | 2.949 | 0.076 | air | asphere |
| 4 | 2.266 | 0.24 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.46 | 0.175 | air | asphere |
| 6 | 3.615 | 0.612 | 1.544 / 55.9 | element 3, asphere |
| 7 | -32 | 0.155 | air | asphere |
| 8 | 3.647 | 0.254 | 1.544 / 55.9 | element 4, asphere |
| 9 | 13.067 | 0.544 | air | asphere |
| 10 | -1.131 | 0.313 | 1.634 / 23.8 | element 5, asphere |
| 11 | -1.307 | 0.28 | air | asphere |
| 12 | -28.027 | 0.9 | 1.535 / 55.7 | element 6, asphere |
| 13 | 3.146 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.12126 | -1.791E-03 | 3.0643E-02 | -4.511E-02 | 1.1983E-02 | 9.3458E-02 | -5.8316E-02 | 0 |
| 3 | -19.127 | -5.0245E-02 | 1.8947E-01 | -7.1721E-02 | 1.7478E-03 | 4.0651E-02 | -4.9157E-03 | 0 |
| 4 | -33.282 | -8.6563E-02 | 1.2076E-01 | 5.6691E-02 | -1.572E-01 | 6.7092E-02 | 5.6853E-03 | 0 |
| 5 | -7.669 | 1.8064E-02 | 9.6196E-02 | 1.0864E-01 | -2.6994E-01 | 1.1786E-01 | 5.7352E-02 | 0 |
| 6 | -42.371 | 5.5124E-02 | 2.6276E-03 | -1.6239E-02 | 2.5068E-02 | 1.8781E-03 | 0 | 0 |
| 7 | 1 | -1.6944E-01 | 4.2489E-02 | -2.2318E-02 | -2.7766E-02 | 2.444E-02 | 0 | 0 |
| 8 | -45.653 | -1.1484E-01 | -1.112E-01 | -5.6364E-02 | -1.7965E-02 | 2.2094E-02 | 6.8712E-02 | -6.0709E-02 |
| 9 | 9.4826 | -1.6281E-02 | -1.0223E-01 | 2.1317E-02 | 2.8186E-02 | -1.9268E-03 | -3.7867E-03 | 0 |
| 10 | -2.931 | -9.0271E-02 | -8.741E-03 | 1.1137E-01 | -4.781E-02 | -3.7282E-03 | 1.0021E-03 | -4.9109E-04 |
| 11 | -0.65389 | 4.1455E-02 | -1.7099E-02 | 3.376E-02 | 8.7672E-03 | -5.6339E-03 | -4.0762E-03 | 1.4667E-03 |
| 12 | -4.0353 | -1.6111E-01 | 9.5554E-02 | -6.5222E-02 | 3.8474E-02 | -1.2281E-02 | 1.8974E-03 | -1.1305E-04 |
| 13 | -16.622 | -5.6268E-02 | 2.4745E-02 | -1.2885E-02 | 4.4307E-03 | -9.1613E-04 | 1.0173E-04 | -4.6389E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.14 | mm | 0.0166 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.32 | mm | 0.0586 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.01 | mm | 0.0481 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.21 | mm | 0.0737 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -42.92 | mm | 0.343 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.23 | mm | 0.0418 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
