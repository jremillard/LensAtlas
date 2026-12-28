# Wide-angle lens, 5 elements, 2.3 mm, f/2.25

- lens: US10209488B2/embodiment-4
- source: US10209488B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.3
- f_number: 2.25
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 2.3 mm at f/2.25, with a half field of 53 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.445 | 0.25 | 1.566 / 37.4 | element 1, asphere |
| 2 | -3.287 | 0.833 | air | asphere |
| 3 | infinity | -0.025 | air | stop |
| 4 | 3.13 | 1.004 | 1.544 / 56 | element 2, asphere |
| 5 | -1.48 | 0.025 | air | asphere |
| 6 | 2.122 | 0.201 | 1.669 / 19.5 | element 3, asphere |
| 7 | 1.369 | 0.467 | air | asphere |
| 8 | -2.999 | 0.679 | 1.53 / 55.8 | element 4, asphere |
| 9 | -0.937 | 0.224 | air | asphere |
| 10 | -6.231 | 0.722 | 1.614 / 26 | element 5, asphere |
| 11 | 1.248 | 0.4 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.052 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.95554 | 3.0258E-01 | -2.2681E-01 | 1.7892E-01 | -9.7051E-02 | 3.1961E-02 | -4.714E-03 | 0 |
| 2 | 6.8882 | 3.807E-01 | -2.3941E-01 | 2.3931E-01 | -9.5996E-02 | 2.9523E-03 | 2.0837E-02 | 0 |
| 4 | -53.625 | 2.0174E-01 | -3.7618E-01 | 2.7192E-01 | 2.0646E-01 | -6.8034E-01 | 0 | 0 |
| 5 | -1.2151 | -2.2234E-03 | -5.9492E-02 | 2.5809E-01 | -5.6239E-01 | 2.6075E-01 | 0 | 0 |
| 6 | 1.235 | -2.9987E-01 | 1.9272E-01 | -5.7207E-02 | -1.642E-01 | 1.5999E-01 | -8.7259E-02 | 0 |
| 7 | -1.3935 | -2.6206E-01 | 2.5028E-01 | -1.4913E-01 | 3.3587E-02 | -4.4357E-03 | 1.2936E-03 | 0 |
| 8 | 1.5714 | 7.4136E-02 | -1.0237E-01 | 2.5364E-01 | -2.1783E-01 | 5.1664E-02 | 3.1432E-02 | -1.6411E-02 |
| 9 | -1.337 | 1.5328E-01 | -4.5263E-01 | 8.0324E-01 | -7.793E-01 | 4.5922E-01 | -1.4644E-01 | 1.8733E-02 |
| 10 | -23.626 | -1.4488E-01 | -2.073E-01 | 5.2053E-01 | -5.1161E-01 | 2.5473E-01 | -6.1721E-02 | 5.7679E-03 |
| 11 | -5.614 | -1.1556E-01 | 6.7829E-02 | -2.4727E-02 | 5.4868E-03 | -7.2955E-04 | 5.2483E-05 | -1.5492E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.3 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -18.89 | mm | 0.151 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.45 | mm | 0.0516 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
