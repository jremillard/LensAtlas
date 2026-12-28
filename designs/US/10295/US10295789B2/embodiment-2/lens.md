# Miniature camera lens, 4 elements, 5.38 mm, f/2.4

- lens: US10295789B2/embodiment-2
- source: US10295789B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.38
- f_number: 2.4
- half_field_deg: 22.85
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Four-piece optical lens
system". It has 4 elements and 8 aspheric surfaces. The focal length is 5.38 mm at f/2.4, with a
half field of 22.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.361 | air |  |
| 2 | infinity | -0.361 | air | stop |
| 3 | 1.637 | 0.968 | 1.535 / 55.6 | element 1, asphere |
| 4 | -17.974 | 0.125 | air | asphere |
| 5 | 33.342 | 0.34 | 1.65 / 21.4 | element 2, asphere |
| 6 | 2.648 | 1.487 | air | asphere |
| 7 | -17.375 | 0.592 | 1.65 / 21.4 | element 3, asphere |
| 8 | -3.833 | 0.33 | air | asphere |
| 9 | -2.323 | 0.3 | 1.535 / 55.6 | element 4, asphere |
| 10 | -96.551 | 0.48 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -1.5074 | 3.6395E-02 | 2.7819E-03 | -1.2326E-03 | 2.5138E-04 | -7.1782E-04 | 9.043E-04 |
| 4 | 233.19 | 5.1545E-03 | 1.2066E-02 | -6.7612E-03 | 1.1407E-02 | 4.0037E-03 | -2.6092E-03 |
| 5 | 494.53 | 7.2428E-03 | 2.2542E-02 | -4.1454E-03 | 1.697E-02 | 6.2224E-03 | -8.2061E-03 |
| 6 | 1.471 | 3.1538E-02 | 2.1158E-02 | 3.5636E-02 | -2.7769E-02 | 4.3302E-02 | -4.7972E-03 |
| 7 | 107.34 | -6.1811E-02 | 2.024E-02 | -8.4543E-02 | 5.5746E-02 | -2.664E-02 | 3.6981E-03 |
| 8 | 4.5391 | -1.7001E-02 | 4.3422E-02 | -8.5867E-02 | 5.2711E-02 | -1.5933E-02 | 1.9679E-03 |
| 9 | 0.55188 | -1.1618E-02 | 5.0709E-02 | -5.8187E-02 | 3.8078E-02 | -1.1299E-02 | 1.247E-03 |
| 10 | 249.81 | -4.4608E-02 | -1.205E-03 | 7.2496E-03 | -2.533E-03 | 2.8879E-04 | -1.1628E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.38 | mm | 0.0215 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.4 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.37 | mm | 0.059 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.44 | mm | 0.0355 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 7.43793): printed element focal length is about 1%
  short of the value from the table's index (V=21.4 element, probably another wavelength or rounded
  index).
