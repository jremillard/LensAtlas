# Miniature camera lens, 6 elements, 4.93 mm, f/2.1

- lens: US10209489B2/example-3
- source: US10209489B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.93
- f_number: 2.1
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 4.93 mm at f/2.1, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.848 | 0.671 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -68.173 | 0.026 | air | asphere |
| 3 | 5.005 | 0.197 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.206 | 0.46 | air | asphere |
| 5 | 22.302 | 0.63 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -8.541 | 0.257 | air | asphere |
| 7 | -2.87 | 0.443 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -1.837 | 0.504 | air | asphere |
| 9 | -9.145 | 0.666 | 1.6142 / 25.6 | element 5, asphere |
| 10 | 53.875 | 0.337 | air | asphere |
| 11 | -2.629 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -49.259 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.549 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.396E-04 | 8.05E-03 | -6.936E-03 | 4.2E-03 | -2.435E-03 | 1.639E-03 | -5.211E-06 |
| 2 | 0 | -4.838E-02 | 2.167E-01 | -3.661E-01 | 3.9E-01 | -2.635E-01 | 1.082E-01 | -2.084E-02 |
| 3 | 0 | -1.481E-01 | 3.349E-01 | -4.449E-01 | 3.714E-01 | -1.63E-01 | 2.812E-02 | -1.925E-03 |
| 4 | 0 | -1.027E-01 | 1.507E-01 | -1.055E-01 | 2.266E-02 | 6.519E-02 | -5.186E-02 | 9.364E-03 |
| 5 | 0 | -5.072E-02 | -6.816E-03 | -2.708E-02 | 5.051E-02 | -4.362E-02 | 2.477E-02 | -5.4E-03 |
| 6 | 0 | -8.34E-02 | 6.691E-04 | -5.048E-02 | -3.495E-03 | 6.64E-02 | -4.484E-02 | 8.486E-03 |
| 7 | 0 | -3.956E-02 | 1.092E-01 | -1.703E-01 | 1.235E-01 | -3.322E-02 | -7.308E-04 | 2.653E-04 |
| 8 | 0 | 2.952E-02 | 8.734E-02 | -4.234E-02 | 1.44E-02 | -4.729E-03 | 7.978E-04 | 5.553E-06 |
| 9 | 0 | -1.045E-01 | 1.025E-01 | -5.588E-02 | 1.173E-02 | 4.08E-04 | -8.987E-04 | 1.671E-04 |
| 10 | 0 | -1.421E-01 | 8.662E-02 | -2.652E-02 | 2.67E-03 | 4.047E-04 | -1.204E-04 | 8.307E-06 |
| 11 | 0 | -6.433E-02 | 3.887E-02 | -7.524E-03 | 7.355E-04 | -1.131E-05 | -6.455E-06 | 6.216E-07 |
| 12 | 0 | 4.35E-03 | -5.011E-03 | 7.915E-04 | -3.186E-05 | -3.378E-06 | 3.324E-07 | -8.63E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.93 | mm | 0.0197 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.376 | mm | 0.027 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.318 | mm | 0.0505 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.63 | mm | 0.093 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.307 | mm | 0.0665 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.678 | mm | 0.101 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.217 | mm | 0.0417 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
