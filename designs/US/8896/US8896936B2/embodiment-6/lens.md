# Miniature camera lens, 5 elements, 3.66 mm, f/2.6

- lens: US8896936B2/embodiment-6
- source: US8896936B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.6
- half_field_deg: 30.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.6, with a
half field of 30.7 degrees.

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
- Half field: 30.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.553 | 0.322 | 1.544 / 55.9 | element 1, asphere |
| 3 | 3.987 | 0.045 | air | asphere |
| 4 | 1.122 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 0.753 | 0.176 | air | asphere |
| 6 | 2.071 | 0.323 | 1.544 / 55.9 | element 3, asphere |
| 7 | -16.705 | 0.594 | air | asphere |
| 8 | -0.582 | 0.214 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.654 | 0.045 | air | asphere |
| 10 | -45.141 | 0.8 | 1.535 / 55.7 | element 5, asphere |
| 11 | -20.024 | 0.4 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 1.145 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.64413 | 9.4633E-02 | -4.2195E-02 | 5.1439E-02 | 3.182E-01 | -1.5902E-01 | -1.4613E-01 | 0 |
| 3 | 2.8391 | 1.8674E-03 | 6.1278E-01 | -8.098E-01 | 3.1658E-01 | 1.8264E-01 | 2.9087E-01 | 0 |
| 4 | -6.9372 | -7.6912E-02 | 2.0998E-01 | -4.3335E-01 | 7.9145E-02 | -1.552E-02 | 3.1086E-02 | 0 |
| 5 | -2.7465 | -1.5593E-01 | 3.933E-01 | -1.0353E+00 | 5.1197E-01 | -3.5264E-02 | -1.1087E-01 | 0 |
| 6 | -0.3768 | 4.7962E-02 | 1.2942E-01 | 1.9433E-02 | -3.0705E-01 | -3.944E-01 | 4.0173E-01 | -7.6075E-02 |
| 7 | -20.581 | 5.1526E-02 | 1.8102E-01 | 1.2847E-01 | -1.6603E-01 | 2.6911E-01 | -1.9841E-02 | 0 |
| 8 | -0.89317 | 4.8478E-02 | 5.1511E-01 | 3.6857E-01 | -4.7934E-01 | 1.9676E-02 | 2.1918E-02 | -7.098E-03 |
| 9 | -0.84628 | 1.078E-01 | 2.1666E-01 | 2.2297E-01 | 1.0603E-01 | -1.0014E-01 | -1.9475E-01 | 7.0503E-02 |
| 10 | -1 | -8.2138E-02 | -1.1729E-02 | -1.6307E-02 | 1.0255E-02 | 1.0563E-02 | 3.1423E-03 | -3.9784E-03 |
| 11 | -1 | -1.1592E-01 | 4.7214E-02 | -2.6052E-02 | 3.9045E-03 | 8.3109E-04 | -3.0603E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.46 | mm | 0.0357 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.81 | mm | 0.0385 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 50.34 | mm | 0.403 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 66.53 | mm | 0.532 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: thicknesses, aspheric
  terms.
- The stop distance is printed as -0.91, a misprint; it is read as -0.19, which follows from the
  printed Sd/Td = 0.93.
- **Doubtful value** `f_element4` (calculated 51.661): weak meniscus, very sensitive to the rounding
  of the radii -0.582 and -0.654 (51.66 against the printed 50.34).
