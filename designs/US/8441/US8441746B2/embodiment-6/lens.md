# Wide-angle lens, 6 elements, 1.4 mm, f/2.05

- lens: US8441746B2/embodiment-6
- source: US8441746B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.4
- f_number: 2.05
- half_field_deg: 90.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide angle photographic lens
assembly". It has 6 elements and 10 aspheric surfaces. The focal length is 1.4 mm at f/2.05, with a
half field of 90.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.98 | 1.17 | 1.804 / 46.6 | element 1 |
| 2 | 2.638 | 2.03 | air |  |
| 3 | -4.6246 | 3.197 | 1.634 / 23.8 | element 2, asphere |
| 4 | -3.2572 | 0.115 | air | asphere |
| 5 | infinity | 0.239 | air | stop |
| 6 | -1.65766 | 1.161 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.77751 | 0.1 | air | asphere |
| 8 | 2.84453 | 1.443 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.64071 | 0.119 | air | asphere |
| 10 | -1.23786 | 0.549 | 1.634 / 23.8 | element 5, asphere |
| 11 | 4.1496 | 0.1 | air | asphere |
| 12 | 2.55998 | 1.677 | 1.535 / 56.3 | element 6, asphere |
| 13 | -2.38303 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.516 / 64.1 |  |
| 15 | infinity | 0.5 | air |  |
| 16 | infinity | 0.4 | 1.516 / 64.1 |  |
| 17 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -12.7715 | -9.37027E-03 | 1.97777E-03 | -1.06818E-04 | -7.57781E-06 | -1.98011E-23 |
| 4 | -25.0525 | -4.00877E-02 | 6.1648E-02 | -6.50013E-02 | 2.15978E-02 | -1.98011E-23 |
| 6 | 0.945638 | 1.0042E-01 | -1.75604E-01 | 1.88498E-01 | -1.58537E-01 | -1.98011E-23 |
| 7 | 0.442429 | -3.70307E-02 | -2.5687E-02 | 3.45556E-02 | -1.19935E-02 | -1.98011E-23 |
| 8 | -0.497611 | -5.30149E-02 | -1.58356E-02 | 1.09255E-02 | -1.83987E-03 | -1.98011E-23 |
| 9 | -5.61387 | -6.65608E-02 | 2.28613E-03 | 5.44174E-03 | -9.82856E-04 | -1.98011E-23 |
| 10 | -1.91178 | 2.49823E-02 | -3.02006E-03 | -4.81285E-04 | 2.24602E-04 | -1.98011E-23 |
| 11 | 2.50458 | 2.16554E-03 | -1.97246E-03 | -1.15787E-04 | -1.87045E-04 | 0 |
| 12 | -0.909652 | -1.53511E-02 | -9.2412E-03 | 4.3619E-03 | -5.54381E-04 | 0 |
| 13 | -6.07021 | -1.02703E-02 | 3.85971E-03 | -2.39172E-03 | 4.46109E-04 | -1.98011E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.8 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 19.37 | mm | 0.155 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.19 | mm | 0.0175 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.62 | mm | 0.021 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
