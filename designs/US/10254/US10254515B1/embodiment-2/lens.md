# Miniature camera lens, 7 elements, 3.906 mm, f/2.18

- lens: US10254515B1/embodiment-2
- source: US10254515B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.906
- f_number: 2.18
- half_field_deg: 37.39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 14 aspheric surfaces. The focal length is 3.906 mm at f/2.18, with a half field of
37.39 degrees.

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
- Half field: 37.39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.095 | air | stop in the patent, stop |
| 2 | 1.238 | 0.21 | 1.6509 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 0.994 | 0.175 | air | 2 in the patent, asphere |
| 4 | 1.706 | 0.478 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 9.536 | 0.255 | air | 4 in the patent, asphere |
| 6 | 3.567 | 0.526 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | 9.276 | 0.403 | air | 6 in the patent, asphere |
| 8 | -2.925 | 0.576 | 1.8211 / 24.06 | 7 in the patent, element 4, asphere |
| 9 | -5.157 | 0.18 | air | 8 in the patent, asphere |
| 10 | -3.081 | 0.511 | 1.5352 / 56.09 | 9 in the patent, element 5, asphere |
| 11 | -1.031 | 0.03 | air | 10 in the patent, asphere |
| 12 | 4.135 | 0.342 | 1.8208 / 42.71 | 11 in the patent, element 6, asphere |
| 13 | 2.938 | 0.05 | air | 12 in the patent, asphere |
| 14 | 1.503 | 0.28 | 1.6509 / 21.52 | 13 in the patent, element 7, asphere |
| 15 | 0.85 | 0.778 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.7577 | -3.3899E-02 | -3.7892E-02 | -1.1236E-02 | -6.5437E-02 | 6.1294E-02 | 1.0623E-02 | -3.1633E-02 |
| 3 | -1.7934 | -4.243E-03 | -9.686E-02 | 2.5274E-02 | 5.217E-03 | -8.4979E-02 | -5.1343E-02 | 7.4153E-02 |
| 4 | -0.67428 | -2.4649E-02 | -6.8069E-03 | 1.2469E-01 | 8.7005E-03 | -8.0778E-02 | 3.4522E-02 | 5.0675E-03 |
| 5 | 0 | -1.101E-01 | 8.4869E-02 | -2.2287E-02 | 1.9076E-01 | -1.2674E-02 | -3.4484E-02 | 7.4445E-02 |
| 6 | -0.30451 | -1.0251E-01 | -4.7662E-02 | 9.7941E-02 | -3.3251E-02 | 9.7199E-03 | 1.6034E-03 | 3.3051E-03 |
| 7 | 0 | -4.5039E-02 | -7.1619E-02 | 3.7668E-02 | -3.3024E-03 | -6.8626E-04 | 4.6233E-04 | -8.6198E-04 |
| 8 | 0.59376 | -4.5559E-02 | -6.1016E-03 | 2.3648E-02 | -1.0196E-02 | 6.8482E-03 | 7.007E-03 | -5.2614E-03 |
| 9 | 0.033929 | -6.8995E-02 | 4.3371E-02 | -1.2909E-02 | 4.99E-03 | 1.5166E-04 | -1.9833E-03 | 1.0435E-03 |
| 10 | -0.61542 | 1.6167E-02 | 2.2293E-02 | -3.8598E-03 | -2.3725E-03 | -7.2634E-04 | 9.8766E-05 | 1.8442E-04 |
| 11 | -4.1388 | -3.008E-02 | 3.9615E-02 | -6.001E-03 | -6.8764E-04 | -1.2457E-04 | 2.7113E-05 | 1.4352E-05 |
| 12 | 0 | -2.9568E-02 | 6.9272E-04 | 2.8669E-04 | 2.0313E-05 | -7.717E-06 | -6.8539E-09 | 0 |
| 13 | -2.9655 | -1.7811E-02 | -2.4057E-03 | 5.8178E-04 | -8.157E-05 | -8.6498E-07 | 5.4393E-07 | 6.3251E-08 |
| 14 | -4.1497 | -4.0445E-02 | 3.8062E-03 | -3.2661E-04 | 6.3435E-06 | 3.4846E-06 | 4.9961E-09 | 1.1096E-09 |
| 15 | -4.2853 | -3.5762E-02 | 3.3653E-03 | 4.8487E-05 | -1.0728E-05 | -3.1274E-07 | -4.2051E-08 | -1.5051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.906 | mm | 0.0156 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.698 | mm | 0.0936 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.789 | mm | 0.0303 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.455 | mm | 0.0836 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.254 | mm | 0.074 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.655 | mm | 0.0212 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -14.146 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.596 | mm | 0.0288 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
