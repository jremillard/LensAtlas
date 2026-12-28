# Miniature camera lens, 6 elements, 4.382 mm, f/2.2

- lens: US10416413B2/embodiment-2
- source: US10416413B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.382
- f_number: 2.2
- half_field_deg: 41.53
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.382 mm at f/2.2, with a half field of
41.53 degrees.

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
- Half field: 41.53 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.2 | air | stop in the patent, stop |
| 2 | 1.933 | 0.474 | 1.713 / 53.87 | 1 in the patent, element 1, asphere |
| 3 | 6.931 | 0.048 | air | 2 in the patent, asphere |
| 4 | 6.762 | 0.291 | 1.6448 / 22.44 | 3 in the patent, element 2, asphere |
| 5 | 3.137 | 0.384 | air | 4 in the patent, asphere |
| 6 | -26.905 | 0.725 | 1.5439 / 55.95 | 5 in the patent, element 3, asphere |
| 7 | -5.264 | 0.281 | air | 6 in the patent, asphere |
| 8 | -4.47 | 0.299 | 1.902 / 25.1 | 7 in the patent, element 4, asphere |
| 9 | -10.527 | 0.315 | air | 8 in the patent, asphere |
| 10 | 3.093 | 0.613 | 1.5352 / 56.12 | 9 in the patent, element 5, asphere |
| 11 | -9.385 | 0.815 | air | 10 in the patent, asphere |
| 12 | -1.424 | 0.25 | 1.5352 / 56.12 | 11 in the patent, element 6, asphere |
| 13 | -10.654 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.14 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4696 | 2.4128E-03 | -4.8055E-03 | -1.8662E-02 | 6.4051E-04 | -9.3623E-03 | 5.2049E-03 | -7.4901E-03 |
| 3 | 13.68 | -1.2973E-01 | 9.0537E-02 | -3.4325E-02 | -3.3698E-02 | 7.2476E-03 | 4.4098E-03 | -2.8908E-03 |
| 4 | 29.75 | -1.5478E-01 | 1.8899E-01 | -5.664E-02 | -2.6305E-02 | 7.8307E-03 | 1.158E-02 | -6.2377E-03 |
| 5 | 5.5061 | -3.3387E-02 | 7.1694E-02 | -2.7147E-02 | 2.0782E-02 | -3.124E-02 | 4.3506E-02 | -2.0938E-02 |
| 6 | 0 | -6.5905E-02 | -1.2904E-02 | -1.6409E-02 | -1.3085E-02 | 3.4588E-02 | -1.7763E-02 | 1.9692E-02 |
| 7 | -45.808 | -7.6764E-02 | -2.1038E-02 | 9.473E-03 | 6.3809E-03 | -1.2935E-02 | 9.4058E-03 | -1.1372E-03 |
| 8 | -56.546 | -1.2779E-01 | 7.2315E-02 | -1.3903E-02 | -5.0474E-04 | 2.45E-03 | -1.2594E-03 | 1.423E-04 |
| 9 | -89.347 | -1.2029E-01 | 5.9072E-02 | -1.4149E-03 | -2.165E-03 | -3.2862E-04 | 1.1371E-04 | -5.6499E-07 |
| 10 | -8.6876 | -6.4433E-02 | 5.554E-03 | -5.1921E-04 | -9.5597E-04 | 6.4298E-04 | -1.8769E-04 | 1.3373E-05 |
| 11 | 0 | 2.9805E-02 | -2.9392E-02 | 9.2833E-03 | -1.6043E-03 | 1.6246E-04 | -1.7035E-05 | 1.1634E-06 |
| 12 | -1.7206 | 2.2149E-02 | -1.5695E-02 | 5.8182E-03 | -9.9021E-04 | 8.9648E-05 | -4.2318E-06 | 8.3694E-08 |
| 13 | -13.171 | 4.6261E-03 | -8.3039E-03 | 2.6523E-03 | -5.1175E-04 | 5.272E-05 | -2.6558E-06 | 5.9635E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.382 | mm | 0.0175 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.53 deg | 3.928 | mm | 0.0786 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
