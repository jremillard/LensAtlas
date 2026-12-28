# Miniature camera lens, 4 elements, 4.33 mm, f/2.1

- lens: US10761296B2/example-2
- source: US10761296B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.33
- f_number: 2.1
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.33 mm at f/2.1, with a half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1 | air | stop |
| 2 | -17.7675 | 1.1347 | 1.544 / 55.57 | element 1, asphere |
| 3 | -2.653 | 0.4065 | air | asphere |
| 4 | 5.1539 | 0.485 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.5775 | 0.329 | air | asphere |
| 6 | -12.0037 | 3.3265 | 1.535 / 55.66 | element 3, asphere |
| 7 | -1.6293 | 0.05 | air | asphere |
| 8 | 1.6195 | 0.6161 | 1.65 / 21.54 | element 4, asphere |
| 9 | 0.9547 | 1.3 | air | asphere |
| 10 | infinity | 0.665 | 1.517 / 64.17 |  |
| 11 | infinity | 0.4881 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.729881E-02 | 1.895465E-03 | -1.812889E-02 | 1.353093E-02 | -5.432281E-03 | 2.264463E-05 |
| 3 | 0.9293548 | -5.186648E-02 | 3.615508E-02 | -2.226373E-02 | 7.685446E-03 | -1.388732E-03 | -2.7721E-06 |
| 4 | 0.01113224 | -1.494606E-01 | 4.861634E-02 | -1.239077E-02 | 1.596797E-03 | -1.216047E-04 | 1.14712E-06 |
| 5 | -3.117854 | -8.868712E-02 | 3.025477E-02 | -7.676611E-03 | 1.243508E-03 | -8.707941E-05 | 4.543609E-09 |
| 6 | 0 | 3.075017E-02 | -1.683571E-02 | 4.782995E-03 | -5.972026E-04 | 2.768492E-05 | 2.207716E-10 |
| 7 | -0.8423574 | 3.452781E-02 | -8.41141E-03 | 1.511467E-03 | -1.529317E-04 | 6.820812E-06 | -3.496293E-11 |
| 8 | -3.04048 | -1.368847E-02 | -9.611829E-04 | 2.096578E-04 | -3.743564E-06 | -1.461607E-06 | 2.744112E-09 |
| 9 | -2.295416 | -1.89537E-02 | 8.817792E-04 | 1.306055E-04 | -2.167075E-05 | 8.178798E-07 | -1.841091E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.33 | mm | 0.0173 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.6 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
