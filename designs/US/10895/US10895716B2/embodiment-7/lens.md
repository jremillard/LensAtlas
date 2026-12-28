# Miniature camera lens, 6 elements, 5.18 mm, f/2.45

- lens: US10895716B2/embodiment-7
- source: US10895716B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 2.45
- half_field_deg: 25.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 6
elements and 12 aspheric surfaces. The focal length is 5.18 mm at f/2.45, with a half field of 25.5
degrees.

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
- Half field: 25.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.451 | air | stop |
| 2 | 1.476 | 0.632 | 1.545 / 56.1 | element 1, asphere |
| 3 | 20.275 | 0.04 | air | asphere |
| 4 | 6.43 | 0.231 | 1.642 / 22.5 | element 2, asphere |
| 5 | 2.446 | 0.276 | air | asphere |
| 6 | infinity | 0.123 | air |  |
| 7 | 10.11 | 0.317 | 1.639 / 23.2 | element 3, asphere |
| 8 | 4.922 | 0.36 | air | asphere |
| 9 | 9.129 | 0.261 | 1.68 / 18.4 | element 4, asphere |
| 10 | 30.477 | 1.024 | air | asphere |
| 11 | 5.564 | 0.356 | 1.582 / 30.2 | element 5, asphere |
| 12 | 2.013 | 0.145 | air | asphere |
| 13 | 4.528 | 0.375 | 1.68 / 18.4 | element 6, asphere |
| 14 | 6.583 | 0.3 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.54 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.17615 | 1.1286E-02 | -7.6441E-04 | 1.1217E-02 | -4.3238E-03 | 0 | 0 | 0 |
| 3 | -3.2483 | -1.1831E-02 | 1.6459E-01 | -2.3971E-01 | 1.2666E-01 | -1.8124E-02 | 0 | 0 |
| 4 | 10.14 | -9.6618E-02 | 3.1755E-01 | -4.017E-01 | 2.1826E-01 | -3.3827E-02 | 0 | 0 |
| 5 | 0.046172 | -9.0562E-02 | 2.6718E-01 | -2.1163E-01 | 1.1329E-01 | 0 | 0 | 0 |
| 7 | -72.295 | -8.6761E-02 | 2.8973E-01 | -1.9923E-01 | 1.449E-01 | -6.258E-02 | 0 | 0 |
| 8 | -40.47 | -1.1196E-01 | 3.3512E-01 | -2.7606E-01 | 2.2854E-01 | -6.4024E-02 | 0 | 0 |
| 9 | 16.989 | -3.3402E-01 | 1.1363E-01 | -6.0374E-02 | 3.1992E-02 | 0 | 0 | 0 |
| 10 | -16.951 | -2.4904E-01 | 9.5368E-02 | -2.6518E-02 | 9.3918E-03 | 5.3256E-03 | 0 | 0 |
| 11 | -56.524 | -1.2199E-01 | -5.6251E-02 | 7.8653E-02 | -3.2789E-02 | 5.9264E-03 | -1.1909E-04 | -6.1145E-05 |
| 12 | -0.039787 | -1.5932E-01 | 9.8281E-03 | 1.5364E-02 | -1.3562E-02 | 5.4422E-03 | -1.1035E-03 | 8.6775E-05 |
| 13 | -2.1318 | -1.2267E-01 | 7.7689E-02 | -5.4822E-02 | 2.4245E-02 | -5.7805E-03 | 7.0466E-04 | -3.5284E-05 |
| 14 | 0.73598 | -1.3734E-01 | 5.8684E-02 | -1.7128E-02 | 2.419E-03 | 2.2129E-04 | -1.0387E-04 | 8.0614E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.89 | mm | 0.0231 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.3 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.39 | mm | 0.123 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 19.07 | mm | 0.153 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 19.86 | mm | 0.159 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
