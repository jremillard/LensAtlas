# Miniature camera lens, 5 elements, 2.911 mm, f/1.75

- lens: US9182573B1/embodiment-11
- source: US9182573B1
- example: Embodiment 11, TABLE-US-00030 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.911
- f_number: 1.75
- half_field_deg: 44.89
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Glory Science Co., Ltd. from the patent "Imaging lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 2.911 mm at f/1.75, with a half field of 44.89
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
- Half field: 44.89 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.144 | 0.4 | 1.533 / 55.7 | element 1, stop, asphere |
| 2 | 6.267 | 0.21 | air | asphere |
| 3 | 2.171 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 4 | 1.717 | 0.16 | air | asphere |
| 5 | 12.313 | 0.82 | 1.533 / 55.7 | element 3, asphere |
| 6 | -1.839 | 0.31 | air | asphere |
| 7 | -0.61 | 0.25 | 1.65 / 21.4 | element 4, asphere |
| 8 | -0.933 | 0.03 | air | asphere |
| 9 | 1.026 | 0.88 | 1.544 / 55.9 | element 5, asphere |
| 10 | 1.119 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -12.18 | 1.3554E-01 | -1.2943E-01 | 9.8942E-02 | -1.4782E-01 | 1.9392E-01 | -1.4621E-01 | 0 |
| 2 | 40 | -1.3561E-01 | 6.1719E-02 | -1.2275E-01 | -1.4827E-04 | 3.2683E-02 | -9.0508E-03 | -6.436E-02 |
| 3 | 3.2482 | -3.819E-01 | 1.924E-02 | 8.7677E-02 | -5.2624E-01 | 6.8785E-01 | -4.1051E-01 | 0 |
| 4 | 0.018752 | -2.9371E-01 | 9.1467E-02 | -6.4193E-02 | 2.3375E-02 | -3.3564E-02 | 1.4528E-02 | 0 |
| 5 | -38.463 | -5.8203E-02 | -1.3089E-02 | 2.2597E-02 | -1.2228E-01 | 1.2405E-01 | -3.2193E-02 | 0 |
| 6 | 0.28283 | -1.4579E-01 | 1.027E-01 | -2.1648E-01 | 3.1669E-01 | -2.0458E-01 | 4.9825E-02 | 0 |
| 7 | -3.6338 | -2.1495E-01 | 1.8731E-02 | 1.734E-01 | -1.9377E-02 | -7.81E-02 | 2.6728E-02 | 0 |
| 8 | -0.88042 | 1.8837E-01 | -1.3849E-01 | 8.4331E-02 | 3.7872E-02 | -5.2587E-02 | 1.342E-02 | 0 |
| 9 | -8.345 | -7.2934E-02 | -4.5297E-02 | 4.7443E-02 | -2.8826E-02 | 9.7845E-03 | -1.4443E-03 | 0 |
| 10 | -4.2408 | -4.7802E-02 | 4.0786E-03 | 2.11E-03 | -1.0548E-03 | 1.744E-04 | -1.0996E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.911 | mm | 0.0116 | printed | TABLE-US-00030 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.908 | mm | 0.0473 | printed | TABLE-US-00030 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.306 | mm | 0.122 | printed | TABLE-US-00030 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.062 | mm | 0.0245 | printed | TABLE-US-00030 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.896 | mm | 0.0312 | printed | TABLE-US-00030 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.256 | mm | 0.042 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
