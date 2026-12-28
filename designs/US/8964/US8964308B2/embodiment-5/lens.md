# Miniature camera lens, 5 elements, 3.6 mm, f/2.18

- lens: US8964308B2/embodiment-5
- source: US8964308B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.18
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.18, with a
half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.113 | 0.724 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.968 | -0.152 | air | asphere |
| 3 | infinity | 0.46 | air | stop |
| 4 | -100 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.696 | 0.188 | air | asphere |
| 6 | 5.705 | 0.469 | 1.535 / 56.3 | element 3, asphere |
| 7 | -4.287 | 0.387 | air | asphere |
| 8 | -0.728 | 0.264 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.967 | 0.045 | air | asphere |
| 10 | 1.414 | 1.082 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.415 | 0.7 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.505 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.5332 | -4.1405E-02 | -1.8348E-02 | -3.1663E-02 | -6.2073E-02 | 1.3623E-01 | -8.6482E-02 | 0 |
| 2 | -14.429 | -1.4386E-01 | 6.0108E-02 | -4.9175E-02 | 2.6449E-02 | -9.8098E-02 | 8.1892E-02 | 0 |
| 4 | -1 | -1.8972E-01 | 2.1003E-01 | -1.5384E-01 | -2.3333E-02 | 6.8831E-02 | -3.4432E-02 | 0 |
| 5 | -26.375 | -7.5168E-02 | -1.6993E-02 | 1.5263E-01 | -2.9115E-01 | 1.8506E-01 | -4.1275E-02 | 0 |
| 6 | 3 | -1.2675E-01 | -3.3771E-03 | 4.3135E-02 | 6.1845E-03 | -3.9735E-02 | 3.8259E-02 | -1.0683E-02 |
| 7 | -2.2262 | -6.7222E-02 | -3.519E-02 | 4.3643E-02 | 3.3982E-02 | -1.8315E-02 | -1.5956E-02 | 9.2137E-03 |
| 8 | -3.8211 | -5.8751E-02 | -1.6804E-02 | 1.2045E-01 | -4.8357E-02 | -7.797E-03 | 2.2879E-03 | 2.0825E-04 |
| 9 | -0.73332 | 1.6729E-01 | -4.0552E-02 | 2.125E-02 | 1.1734E-02 | -2.0035E-03 | -2.1788E-03 | 6.587E-04 |
| 10 | -12.866 | -1.2031E-01 | 4.934E-02 | -4.2593E-02 | 2.1526E-02 | -5.6035E-03 | 8.6236E-04 | -6.209E-05 |
| 11 | -5.6116 | -5.9863E-02 | 2.1984E-02 | -8.7317E-03 | 2.3043E-03 | -3.7444E-04 | 3.3248E-05 | -1.2553E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.65 | mm | 0.0372 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.1 | mm | 0.0648 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.91 | mm | 0.0793 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
