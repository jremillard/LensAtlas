# Miniature camera lens, 6 elements, 3.876 mm, f/1.73

- lens: US11054617B2/embodiment-2
- source: US11054617B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.876
- f_number: 1.73
- half_field_deg: 36.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Imaging optical lens
having lenses of +−−−+− refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.876 mm at f/1.73, with a half field of 36.39 degrees.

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
- Half field: 36.3865 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.503 | air | stop in the patent, stop |
| 2 | 1.503 | 0.792 | 1.5285 / 95.27 | 1 in the patent, element 1, asphere |
| 3 | 4.942 | 0.093 | air | 2 in the patent, asphere |
| 4 | 4.367 | 0.23 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 3.204 | 0.308 | air | 4 in the patent, asphere |
| 6 | -53.442 | 0.433 | 1.5445 / 55.99 | 5 in the patent, element 3, asphere |
| 7 | -56.772 | 0.118 | air | 6 in the patent, asphere |
| 8 | 133.154 | 0.266 | 1.615 / 25.92 | 7 in the patent, element 4, asphere |
| 9 | 8.996 | 0.191 | air | 8 in the patent, asphere |
| 10 | 4.988 | 0.748 | 1.5445 / 55.99 | 9 in the patent, element 5, asphere |
| 11 | -1.494 | 0.165 | air | 10 in the patent, asphere |
| 12 | -5.488 | 0.336 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.255 | 0.567 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.284 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.25 | -3E-03 | 9.42E-02 | -2.65E-01 | 4.62E-01 | -4.49E-01 | 2.31E-01 | -4.84E-02 |
| 3 | 15.1 | -4.15E-02 | -9.71E-02 | 3.84E-01 | -6.72E-01 | 6.28E-01 | -3.03E-01 | 5.45E-02 |
| 4 | 9.29 | -1.32E-01 | 5.96E-02 | 9.78E-02 | -2.41E-01 | 2.74E-01 | -1.63E-01 | 3.86E-02 |
| 5 | 9.11 | -1.32E-01 | 1.47E-01 | -4.4E-01 | 1.18E+00 | -1.85E+00 | 1.48E+00 | -4.81E-01 |
| 6 | 373 | -1.36E-01 | 1.56E-01 | -7.67E-01 | 1.65E+00 | -2.05E+00 | 1.3E+00 | -3.11E-01 |
| 7 | -500 | -1.63E-01 | -1.28E-01 | 9.53E-01 | -2.79E+00 | 3.82E+00 | -2.55E+00 | 6.73E-01 |
| 8 | -500 | -2.41E-01 | -5.93E-03 | 7.02E-01 | -1.79E+00 | 2.02E+00 | -1.1E+00 | 2.26E-01 |
| 9 | 7.52 | -2.54E-01 | 1.63E-01 | -8.36E-02 | 2.98E-02 | 1.24E-02 | -1.37E-02 | 2.88E-03 |
| 10 | -27.6 | 1.76E-02 | -8.58E-02 | 5.39E-02 | -3.28E-02 | 1.17E-02 | -1.88E-03 | 1.36E-04 |
| 11 | -9.44 | 9.82E-02 | -4.16E-02 | -6.17E-03 | 6.33E-03 | -1.41E-03 | 1.15E-04 | -1.77E-06 |
| 12 | -0.849 | -1.51E-01 | 8.76E-02 | -2.6E-02 | 6.5E-03 | -1.39E-03 | 1.87E-04 | -1.1E-05 |
| 13 | -10.2 | -1.23E-01 | 6.77E-02 | -2.8E-02 | 7.29E-03 | -1.14E-03 | 1.02E-04 | -4.04E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.876 | mm | 0.0155 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.777 | mm | 0.0302 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.542 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1746.339 | mm | 14 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.558 | mm | 0.124 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.192 | mm | 0.0175 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.867 | mm | 0.0149 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
- **Doubtful value** `f_element2` (calculated -19.7444): printed -19.542, table gives -19.744 (about
  1% apart; weak element, rounded data).
- **Doubtful value** `f_element4` (calculated -15.7003): printed -15.558, table gives -15.7 (about
  1% apart; weak element, rounded data).
