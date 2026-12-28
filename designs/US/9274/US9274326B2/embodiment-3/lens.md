# Zoom lens, 9 elements, 3.35 to 18.554 mm, f/2.47 to 7.02

- lens: US9274326B2/embodiment-3
- source: US9274326B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.35 to 18.554
- f_number: 2.47 to 7.02
- half_field_deg: 65.69 to 11.99
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Intellectual Property Management Co., Ltd. from the patent "Zoom lens
system, imaging device and camera". It has 9 elements and 9 aspheric surfaces. The focal length is
3.35 to 18.554 mm at f/2.47 to 7.02, with a half field of 65.69 to 11.99 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 3.3499 | 2.47058 | 65.6913 | 11.9088 | 2.354 | 1.6 | 0.497568 |
| 2 | 7.8785 | 3.77635 | 27.6256 | 3.8006 | 3.568 | 4.5766 | 0.524349 |
| 3 | 18.5539 | 7.02377 | 11.9865 | 0.5 | 4.5 | 13.3628 | 0.441031 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.9299 | 0.3 | 1.883 / 40.8 | element 1 |
| 2 | 6.1609 | 3.6652 | air |  |
| 3 | 33.5242 | 0.3 | 1.8047 / 41 | element 2, asphere |
| 4 | 6.9991 | 0.6341 | air | asphere |
| 5 | 7.8772 | 1.2943 | 2.102 / 16.8 | element 3, asphere |
| 6 | 12.4792 | d6 | air | asphere |
| 7 | infinity | -0.2 | air | stop |
| 8 | 3.5674 | 2.9059 | 1.5168 / 64.2 | element 4 |
| 9 | -6.0816 | 0.4 | 2.00272 / 19.3 | element 5 |
| 10 | -12.1583 | 0.15 | air |  |
| 11 | 2.853 | 0.7542 | 1.52996 / 55.8 | element 6, asphere |
| 12 | 2.3435 | d12 | air | asphere |
| 13 | 5.2435 | 0.6 | 1.52996 / 55.8 | element 7, asphere |
| 14 | 3.8394 | d14 | air | asphere |
| 15 | 25.9654 | 1.4274 | 1.75501 / 51.2 | element 8, asphere |
| 16 | -24.1476 | 0.5 | 1.497 / 81.6 | element 9 |
| 17 | -50 | 0.31 | air |  |
| 18 | infinity | 0.6 | 1.5168 / 64.2 |  |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -3.20238E-03 | 2.17658E-04 | -6.31363E-06 | 6.74808E-08 | 0 | 0 | 0 |
| 4 | 0 | -2.86474E-03 | 2.03332E-04 | -3.9735E-06 | 4.16378E-09 | 0 | 0 | 0 |
| 5 | 0 | -3.16879E-04 | 6.75792E-05 | -6.36942E-06 | 4.58581E-07 | -3.11896E-08 | 1.16039E-09 | -1.5698E-11 |
| 6 | 0 | -6.39966E-04 | 1.0304E-04 | -7.80486E-06 | 1.78116E-07 | -1.32873E-10 | 0 | 0 |
| 11 | 0 | -6.83493E-03 | -1.67841E-03 | -3.0473E-04 | -2.98412E-06 | 9.47513E-07 | 0 | 0 |
| 12 | 0 | -3.62109E-03 | -1.97182E-03 | -7.75409E-04 | 5.84871E-05 | 0 | 0 | 0 |
| 13 | 0 | -1.48948E-02 | 1.54731E-03 | -1.52913E-04 | 1.01043E-05 | 0 | 0 | 0 |
| 14 | 0 | -1.7986E-02 | 1.79049E-03 | -1.8602E-04 | 1.01395E-05 | 0 | 0 | 0 |
| 15 | 0 | -3.52868E-04 | 4.73256E-05 | -1.50508E-06 | 1.418E-08 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3499 | mm | 0.0134 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.49765 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 65.6913 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 7.8785 | mm | 0.0315 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.52454 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 27.6256 deg, position 2 | 3.8 | mm | 0.076 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 18.5539 | mm | 0.0742 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.44171 | mm | 0.00928 | printed | TABLE-US-00007 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 11.9865 deg, position 3 | 3.902 | mm | 0.078 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
- **Doubtful value** `ih_1` (calculated 3.66829): compared at half of the printed wide half angle;
  the printed 65.6913 deg is the half field.
- **Doubtful value** `ih_2` (calculated 3.88646): the printed height may be that of the image
  sensor, or a rounded field angle.
