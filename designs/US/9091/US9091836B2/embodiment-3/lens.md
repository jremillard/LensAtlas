# Miniature camera lens, 5 elements, 4.21 mm, f/2.2

- lens: US9091836B2/embodiment-3
- source: US9091836B2
- example: Embodiment 3, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.2
- half_field_deg: 34.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
5 elements and 10 aspheric surfaces. The focal length is 4.21 mm at f/2.2, with a half field of
34.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.421 | 0.64 | 1.544 / 56.1 | element 1, asphere |
| 2 | 4.647 | 0.08 | air | asphere |
| 3 | 3.052 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.803 | 0.49 | air | asphere |
| 5 | -167.85 | 0.48 | 1.544 / 56.1 | element 3, asphere |
| 6 | -2.394 | 0.16 | air | asphere |
| 7 | -0.971 | 0.36 | 1.635 / 24 | element 4, asphere |
| 8 | -1.128 | 0.43 | air | asphere |
| 9 | 4.527 | 0.67 | 1.544 / 56.1 | element 5, asphere |
| 10 | 1.673 | 0.21 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.05367 | 8.025E-03 | 1.514E-02 | 3.207E-03 | -7.845E-03 | 1.837E-02 | 0 |
| 2 | 0 | -1.984E-01 | 3.673E-01 | -4.48E-01 | 4.132E-01 | -1.994E-01 | 0 |
| 3 | 0 | -3.32E-01 | 4.807E-01 | -4.276E-01 | 2.646E-01 | -1.515E-01 | 0 |
| 4 | 2.336 | -1.899E-01 | 2.28E-01 | -8.781E-02 | -8.228E-02 | 3.671E-02 | 0 |
| 5 | 0 | -7.394E-02 | 2.007E-02 | -1.709E-01 | 2.681E-01 | -1.298E-01 | 0 |
| 6 | 0 | 5.194E-02 | -2.272E-02 | -4.804E-02 | 8.263E-02 | -3.874E-02 | 0 |
| 7 | -3.411 | 4.881E-02 | 6.94E-02 | -3.097E-02 | 1.16E-02 | -2.132E-02 | 8.095E-03 |
| 8 | -3.459 | -1.721E-04 | 4.079E-02 | 4.433E-03 | 6.632E-03 | -2.549E-03 | 1.346E-03 |
| 9 | -17.56 | -1.367E-01 | 4.374E-02 | -6.467E-03 | 4.294E-04 | -7.727E-07 | 0 |
| 10 | -8.176 | -6.509E-02 | 1.73E-02 | -3.737E-03 | 4.503E-04 | -3.085E-05 | 8.626E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.55 | mm | 0.0604 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.46 | mm | 0.0357 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -95.01 | mm | 0.76 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.32 | mm | 0.0426 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.32 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- This prescription (Table 7) is the patent's Fourth Embodiment, not the third.
- **Doubtful value** `f_element4` (calculated -100.379): the text and Table 11 print f4 = -95.01,
  the Table 7 prescription gives -100.38.
