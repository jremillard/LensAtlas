# Miniature camera lens, 5 elements, 4.12 mm, f/2.4

- lens: US9335511B2/embodiment-1
- source: US9335511B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.12
- f_number: 2.4
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has
5 elements and 10 aspheric surfaces. The focal length is 4.12 mm at f/2.4, with a half field of 35
degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.381 | 0.63 | 1.544 / 56.1 | element 1, asphere |
| 2 | 8.924 | 0.09 | air | asphere |
| 3 | 4.656 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 4 | 1.988 | 0.37 | air | asphere |
| 5 | -6.107 | 0.37 | 1.544 / 56.1 | element 3, asphere |
| 6 | -2.683 | 0.42 | air | asphere |
| 7 | -1.294 | 0.44 | 1.635 / 24 | element 4, asphere |
| 8 | -1.591 | 0.1 | air | asphere |
| 9 | 2.674 | 0.86 | 1.544 / 56.1 | element 5, asphere |
| 10 | 1.684 | 0.18 | air | asphere |
| 11 | infinity | 0.3 | 1.517 / 64.2 |  |
| 12 | infinity | 0.71 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.1857 | 8.822E-03 | 2.769E-02 | -5.482E-02 | 6.735E-02 | -2.65E-03 | -3.576E-02 |
| 2 | 0 | -1.533E-01 | 3.258E-01 | -4.407E-01 | 3.643E-01 | -1.995E-01 | 0 |
| 3 | 0 | -2.557E-01 | 4.932E-01 | -5.532E-01 | 3.437E-01 | -1.596E-01 | 0 |
| 4 | 3.39 | -1.678E-01 | 2.501E-01 | -1.168E-01 | -1.009E-01 | 7.702E-02 | 0 |
| 5 | 0 | -1.242E-01 | 3.027E-02 | 5.238E-02 | 1.532E-01 | -1.558E-01 | -3.302E-02 |
| 6 | 0 | -4.577E-02 | -2.435E-02 | 9.005E-02 | 8.243E-02 | -1.06E-01 | 1.767E-02 |
| 7 | -7.75 | -1.172E-01 | 2.44E-02 | 3.182E-02 | 1.992E-02 | -4.579E-02 | 1.49E-02 |
| 8 | -7.074 | -1.305E-01 | 6.054E-02 | 5.414E-03 | -6.086E-03 | -1.476E-03 | 6.415E-04 |
| 9 | -17.56 | -1.81E-01 | 8.834E-02 | -1.984E-02 | 2.252E-03 | -1.045E-04 | 0 |
| 10 | -8.176 | -6.832E-02 | 1.848E-02 | -3.813E-03 | 4.408E-04 | -1.997E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.12 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.91 | mm | 0.0233 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.68 | mm | 0.0454 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.44 | mm | 0.0675 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -25.61 | mm | 0.205 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.01 | mm | 0.0961 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.2 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated -5.73934): printed -5.68, table gives -5.739.
