# Miniature camera lens, 5 elements, 4.142 mm, f/2.2

- lens: US8934179B2/embodiment-3
- source: US8934179B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.142
- f_number: 2.2
- half_field_deg: 34.75
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 4.142 mm at f/2.2, with a half field of 34.75 degrees.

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
- Half field: 34.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.872 | 0.591 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -5.548 | 0.047 | air | 2 in the patent, asphere |
| 4 | 6.355 | 0.276 | 1.635 / 23.91 | 3 in the patent, element 2, asphere |
| 5 | 1.71 | 0.458 | air | 4 in the patent, asphere |
| 6 | 8.5 | 0.392 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | 9.6 | 0.338 | air | 6 in the patent, asphere |
| 8 | 7.528 | 0.523 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 736.753 | 0.248 | air | 8 in the patent, asphere |
| 10 | 1.973 | 0.848 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.509 | 0.4 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.6 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.217 | 3.626E-02 | -2.837E-02 | 3.465E-02 | -3.54E-02 | 0 | 0 | 0 |
| 3 | 0 | 1.141E-01 | -1.313E-01 | 4.347E-02 | -1.263E-02 | 0 | 0 | 0 |
| 4 | 0 | 2.186E-02 | 5.007E-02 | -1.746E-01 | 1.461E-01 | -3.23E-02 | 0 | 0 |
| 5 | -0.9585 | -9.693E-02 | 2.423E-01 | -3.158E-01 | 2.226E-01 | -5.368E-02 | 0 | 0 |
| 6 | 0 | -1.324E-01 | 5.992E-02 | 3.496E-03 | -3.148E-02 | 5.376E-02 | -1.885E-02 | 0 |
| 7 | -259.4 | -1.128E-01 | -1.993E-02 | 7.347E-03 | 2.043E-02 | 0 | 0 | 0 |
| 8 | -36.8 | 5.806E-02 | -6.128E-02 | -2.306E-02 | 1.553E-02 | 4.864E-03 | -2.728E-03 | 0 |
| 9 | 0 | -4.213E-02 | 1.01E-01 | -1.037E-01 | 4.024E-02 | -5.715E-03 | 0 | 0 |
| 10 | 0 | -2.636E-01 | 8.066E-02 | -1.206E-02 | -3.81E-03 | 9.779E-04 | 0 | 0 |
| 11 | -2.505 | -1.306E-01 | 4.791E-02 | -1.38E-02 | 2.514E-03 | -2.677E-04 | 8.035E-06 | 7.957E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.142 | mm | 0.0166 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.682 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.733 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 122.879 | mm | 0.983 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.164 | mm | 0.113 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -33.034 | mm | 0.264 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.75 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -3.77131): the printed radii, thickness and N=1.635
  give -3.771, not -3.733 (printed f2 fits N of about 1.642).
