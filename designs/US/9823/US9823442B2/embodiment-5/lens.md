# Miniature camera lens, 5 elements, 4.209 mm, f/1.6

- lens: US9823442B2/embodiment-5
- source: US9823442B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.209
- f_number: 1.6
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.209 mm at
f/1.6, with a half field of 41 degrees.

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
- Half field: 41.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.433 | air | stop |
| 2 | 2.432829617 | 0.556 | 1.565 / 58 | element 1, asphere |
| 3 | 68.36567361 | 0.049 | air | asphere |
| 4 | 3.318817045 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.16201341 | 0.673 | air | asphere |
| 6 | 5.921467302 | 0.2 | 1.65 / 21.4 | element 3, asphere |
| 7 | 6.422508767 | 0.122 | air | asphere |
| 8 | -4.153318524 | 2.125 | 1.565 / 58 | element 4, asphere |
| 9 | -1.159241715 | 0.197 | air | asphere |
| 10 | 1.946246782 | 0.43 | 1.583 / 30.2 | element 5, asphere |
| 11 | 0.817216494 | 0.8 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.851 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -8.002215 | 7.833233E-02 | -2.971191E-02 | 1.247258E-02 | 1.932933E-03 | -3.058413E-03 | 8.065187E-04 |
| 3 | 50 | 3.116555E-02 | -1.169939E-02 | 1.603163E-02 | -1.110678E-02 | 2.768042E-03 | 4.09287E-05 |
| 4 | -18.36652 | 4.563579E-03 | 2.256691E-02 | -1.665279E-02 | 1.359992E-02 | -1.10968E-02 | 3.476141E-03 |
| 5 | -9.812081 | 2.055864E-02 | -1.175321E-02 | 1.332514E-02 | -6.080281E-03 | -4.31508E-03 | 2.059318E-03 |
| 6 | 19.02807 | -1.153176E-01 | -7.534386E-02 | 1.907088E-02 | -2.974293E-02 | 1.883453E-02 | -3.103491E-03 |
| 7 | 7.193842 | -5.076804E-02 | -5.650142E-02 | 1.288231E-02 | 9.385409E-03 | -2.676258E-03 | 2.236405E-04 |
| 8 | -20.24824 | -1.753434E-03 | 1.42517E-02 | -1.21268E-03 | -3.883822E-03 | 1.6228E-03 | -2.033503E-04 |
| 9 | -3.00466 | -3.592889E-02 | 2.340127E-03 | -1.879437E-05 | 1.211638E-04 | -3.696897E-05 | 1.192365E-06 |
| 10 | -20.00386 | -3.710022E-02 | 3.489342E-03 | 7.548091E-05 | -5.625576E-05 | -3.737801E-06 | 3.848981E-07 |
| 11 | -4.347791 | -3.438837E-02 | 5.475362E-03 | -4.513575E-04 | -3.051596E-05 | 6.661925E-06 | -3.083795E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.20882 | mm | 0.0168 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.437 | mm | 0.0355 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.159 | mm | 0.0813 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.258 | mm | 0.0181 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.796 | mm | 0.0224 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated 100.907): printed focal length is at the 555 nm
  reference wavelength, the indices are d-line values.
