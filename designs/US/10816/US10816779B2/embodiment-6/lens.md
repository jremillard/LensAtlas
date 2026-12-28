# Wide-angle lens, 4 elements, 0.65 mm

- lens: US10816779B2/embodiment-6
- source: US10816779B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.65
- f_number: not given
- half_field_deg: 61.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Wide-angle lens assembly and
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 0.65 mm, with a half
field of 61.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 61.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.6117 | 0.2 | 1.62 / 60.5 | element 1, asphere |
| 2 | 0.4687 | 0.502 | air | asphere |
| 3 | 0.6956 | 0.5943 | 1.73 / 29 | element 2, asphere |
| 4 | 4.7763 | 0.3333 | air | asphere |
| 5 | infinity | 0.03 | air | stop in the patent, stop |
| 6 | 43.0572 | 0.2372 | 1.73 / 29 | 5 in the patent, element 3, asphere |
| 7 | -10.9193 | 0.0557 | air | 6 in the patent, asphere |
| 8 | 7.0897 | 0.5349 | 1.62 / 60.5 | 7 in the patent, element 4, asphere |
| 9 | -0.7361 | 0.2435 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.4603 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.0000000000000021259 | 4.7397E-02 | -1.0056E-02 | 1.4271E-03 | -7.2624E-05 | 0 |
| 2 | -0.8634 | -9.2742E-01 | 7.0425E-01 | -4.7675E-01 | 7.8567E-02 | 0 |
| 3 | -0.8702 | -2.8921E-01 | -3.4703E-01 | 3.0841E-01 | -7.2107E-02 | 0 |
| 4 | -3.1433 | -1.9191E-01 | 2.5841E-01 | -2.4593E-01 | 9.1735E-02 | 0 |
| 6 | -10 | -2.6681E-01 | 1.3666E+00 | -5.4627E+01 | 4.919E+02 | -1.5904E-12 |
| 7 | -0.00000000000011898 | -8.5171E-01 | 9.4886E+00 | -3.0552E+01 | 2.6412E+01 | 0 |
| 8 | -0.0000000000000019189 | -1.3381E+00 | 5.333E+00 | 2.0469E-01 | -2.211E+01 | 0 |
| 9 | 0.1245 | 3.2926E-01 | 4.8221E-01 | -4.2387E+00 | 1.124E+01 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.65 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.72 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.04 | mm | 0.00832 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.88 | mm | 0.095 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.1 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element2` (calculated 1.05073): the table's R3, R4, thickness and n=1.73
  give 1.051; printed f2=1.04 does not follow.
