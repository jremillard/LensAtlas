# Miniature camera lens, 6 elements, 4.08 mm, f/2.05

- lens: US9810880B2/embodiment-6
- source: US9810880B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.08
- f_number: 2.05
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.08 mm at f/2.05, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.336 | air | stop |
| 2 | 1.519 | 0.591 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.267 | 0.088 | air | asphere |
| 4 | -68.18 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 4.254 | 0.278 | air | asphere |
| 6 | 3.858 | 0.364 | 1.544 / 55.9 | element 3, asphere |
| 7 | 5.872 | 0.218 | air | asphere |
| 8 | 3.391 | 0.24 | 1.64 / 23.3 | element 4, asphere |
| 9 | 3.029 | 0.396 | air | asphere |
| 10 | 222.798 | 0.612 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.541 | 0.371 | air | asphere |
| 12 | -3.084 | 0.4 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.916 | 0.5 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.287 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.15188 | -9.6679E-03 | 1.6873E-02 | -4.7831E-02 | 2.5111E-02 | 1.2836E-02 | -3.3418E-02 | 0 |
| 3 | -63.393 | -6.4892E-02 | 7.8329E-03 | 6.7093E-02 | -1.6511E-01 | 1.2721E-01 | -3.8886E-02 | 0 |
| 4 | -90 | -1.1768E-01 | 2.2029E-01 | -1.5012E-01 | 2.548E-02 | 5.1443E-02 | -1.2E-02 | 0 |
| 5 | -33.925 | 2.1468E-03 | 1.4448E-01 | -2.5858E-02 | -1.0425E-01 | 1.5274E-01 | -2.1958E-02 | 0 |
| 6 | -69.7 | 2.4634E-02 | -1.5553E-01 | -8.7425E-03 | 1.5148E-01 | -2.6435E-01 | 1.3853E-01 | 0 |
| 7 | -45.581 | -1.282E-01 | 1.521E-01 | -2.7536E-01 | 1.1466E-01 | 1.8983E-02 | -1.863E-02 | 0 |
| 8 | -33.429 | -2.557E-01 | 1.6329E-01 | 5.0571E-02 | -1.9794E-01 | 1.387E-01 | -1.6228E-02 | -1.1271E-02 |
| 9 | -6.5828 | -2.9537E-01 | 1.5995E-01 | 5.4378E-02 | -1.9873E-01 | 2.0274E-01 | -9.3972E-02 | 1.5854E-02 |
| 10 | -1.0602 | -3.6923E-03 | -1.3436E-01 | 1.1893E-01 | -9.762E-02 | 6.3441E-02 | -2.3262E-02 | 3.3566E-03 |
| 11 | -9.5563 | -1.3913E-01 | 1.5681E-01 | -1.7412E-01 | 1.0823E-01 | -3.4356E-02 | 5.4822E-03 | -3.5998E-04 |
| 12 | -35.361 | -3.15E-01 | 2.4774E-01 | -1.5056E-01 | 6.4983E-02 | -1.6373E-02 | 2.1403E-03 | -1.1269E-04 |
| 13 | -16.052 | -1.1497E-01 | 6.3847E-02 | -2.5398E-02 | 6.2878E-03 | -9.358E-04 | 7.494E-05 | -2.4296E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.08 | mm | 0.0163 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.41 | mm | 0.0273 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.25 | mm | 0.05 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.43 | mm | 0.155 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -59.79 | mm | 0.478 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.81 | mm | 0.0225 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
