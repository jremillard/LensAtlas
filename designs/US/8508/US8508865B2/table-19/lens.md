# Miniature camera lens, 4 elements, 3.588 mm, f/2.5

- lens: US8508865B2/table-19
- source: US8508865B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.588
- f_number: 2.5
- half_field_deg: 32.05
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Japan R D Center from the patent "Imaging lens". It has
4 elements and 8 aspheric surfaces. The focal length is 3.588 mm at f/2.5, with a half field of
32.05 degrees.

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
- Half field: 32.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop in the patent, stop |
| 2 | 1.605 | 0.591 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -6.488 | 0.059 | air | 2 in the patent, asphere |
| 4 | 32.195 | 0.328 | 1.64 / 23.4 | 3 in the patent, element 2, asphere |
| 5 | 2.382 | 0.766 | air | 4 in the patent, asphere |
| 6 | -2.324 | 0.708 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -0.831 | 0.092 | air | 6 in the patent, asphere |
| 8 | 3.935 | 0.405 | 1.544 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 0.853 | 0.5 | air | 8 in the patent, asphere |
| 10 | infinity | 0.3 | 1.517 / 64.17 | 9 in the patent |
| 11 | infinity | 0.637 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1.0152 | -2.0664E-03 | 1.0595E-02 | -3.7729E-02 | -4.499E-02 | 0 |
| 3 | -209.58 | -4.5852E-02 | -1.3148E-01 | 1.7762E-01 | -7.9581E-02 | 0 |
| 4 | 0 | 8.4766E-02 | -3.1854E-01 | 5.0493E-01 | -1.8427E-01 | 0 |
| 5 | 4.7693 | 2.9417E-02 | -1.18E-01 | 1.6274E-01 | -6.179E-02 | 0 |
| 6 | -1.2324 | 2.4613E-02 | -1.2733E-01 | 1.1343E-01 | -7.2319E-02 | 2.7387E-02 |
| 7 | -3.929 | -1.2841E-01 | 2.9907E-02 | -4.2303E-03 | 1.9925E-02 | -5.4126E-03 |
| 8 | 0.70111 | -2.0809E-01 | 6.7684E-02 | 6.0232E-03 | -8.0707E-03 | 1.2528E-03 |
| 9 | -6.4745 | -1.2755E-01 | 5.1535E-02 | -1.6822E-02 | 3.4309E-03 | -3.3817E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.588 | mm | 0.0144 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
