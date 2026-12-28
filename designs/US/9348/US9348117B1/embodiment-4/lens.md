# Miniature camera lens, 6 elements, 3.96 mm, f/1.8

- lens: US9348117B1/embodiment-4
- source: US9348117B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 1.8
- half_field_deg: 37.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.96 mm at f/1.8, with a half field of 37.3 degrees.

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
- Half field: 37.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.267 | air | stop |
| 2 | 2.01 | 0.677 | 1.544 / 55.9 | element 1, asphere |
| 3 | 31.53 | 0.075 | air | asphere |
| 4 | 3.387 | 0.245 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.023 | 0.342 | air | asphere |
| 6 | 7.311 | 0.627 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.347 | 0.207 | air | asphere |
| 8 | -1.187 | 0.464 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.778 | 0.05 | air | asphere |
| 10 | 2.354 | 0.522 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.782 | 0.319 | air | asphere |
| 12 | 1.829 | 0.561 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.353 | 0.5 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.439 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.066747 | -1.4946E-02 | 4.4515E-02 | -8.2974E-02 | 5.8251E-02 | -1.404E-02 | -4.8508E-03 | 0 |
| 3 | -88.637 | -1.1394E-01 | 2.5658E-01 | -3.9323E-01 | 3.301E-01 | -1.6484E-01 | 3.4484E-02 | 0 |
| 4 | -62.243 | -8.0633E-02 | 1.4671E-01 | -1.5624E-01 | 9.4313E-02 | -4.7033E-02 | 1.3813E-02 | 0 |
| 5 | -27.217 | 1.3795E-01 | -3.9084E-01 | 6.9752E-01 | -7.3331E-01 | 4.0298E-01 | -9.2071E-02 | 0 |
| 6 | -87.787 | -5.7451E-02 | -1.4867E-02 | -1.7856E-02 | -1.4198E-03 | 2.476E-03 | -5.672E-03 | 0 |
| 7 | -8.4534 | -1.0116E-01 | 4.2395E-02 | -9.9994E-02 | 4.3574E-02 | 8.1761E-02 | -9.6887E-02 | 2.7818E-02 |
| 8 | -0.94945 | 8.9792E-02 | 9.283E-03 | -2.2169E-01 | 3.528E-01 | -2.1724E-01 | 4.6714E-02 | 0 |
| 9 | -8.8397 | -7.6522E-02 | -1.3175E-02 | 4.3013E-02 | -1.6002E-02 | 1.111E-03 | 7.6513E-04 | 0 |
| 10 | -11.847 | 1.1969E-01 | -2.1348E-01 | 1.6043E-01 | -8.6119E-02 | 2.4413E-02 | -2.5903E-03 | 0 |
| 11 | -35.918 | 9.454E-02 | -7.4155E-02 | 1.7788E-02 | -1.5586E-03 | 4.3975E-05 | -4.4295E-06 | 0 |
| 12 | -1.0187 | -3.3501E-01 | 1.4786E-01 | -3.464E-02 | 4.2108E-03 | -1.2426E-04 | -2.439E-05 | 1.8097E-06 |
| 13 | -0.97968 | -3.022E-01 | 1.5623E-01 | -6.449E-02 | 1.8046E-02 | -3.0708E-03 | 2.8257E-04 | -1.0718E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.91 | mm | 0.0313 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.46 | mm | 0.0677 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.11 | mm | 0.0409 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.05 | mm | 0.0644 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.67 | mm | 0.157 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -16.5 | mm | 0.132 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
