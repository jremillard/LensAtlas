# Wide-angle lens, 4 elements, 1.42 mm, f/2.84

- lens: US8982479B2/embodiment-1
- source: US8982479B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.42
- f_number: 2.84
- half_field_deg: 82.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Wide-angle image capturing lens
assembly". It has 4 elements and 6 aspheric surfaces. The focal length is 1.42 mm at f/2.84, with a
half field of 82.6 degrees.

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
- Half field: 82.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.215 | 1 | 1.729 / 54.5 | element 1 |
| 2 | 2.5 | 2.19 | air |  |
| 3 | -4.58 | 1.159 | 1.64 / 23.3 | element 2, asphere |
| 4 | -2.533 | 0.664 | air | asphere |
| 5 | infinity | 0.421 | air | stop |
| 6 | 10.165 | 1.265 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.661 | 0.17 | air | asphere |
| 8 | -0.409 | 0.35 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.708 | 0.3 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.3 | air |  |
| 12 | infinity | 0.8 | 1.517 / 64.2 |  |
| 13 | infinity | 1.005 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 3.5691 | 1.7495E-02 | -4.0283E-03 | 4.8859E-04 | 1.7863E-05 |
| 4 | -8.809 | -1.798E-02 | 1.2812E-03 | 2.0468E-04 | -7.2716E-05 |
| 6 | -1 | -3.438E-02 | -5.8189E-02 | 8.7163E-02 | -1.6733E-01 |
| 7 | -1.4171 | 2.3023E-01 | -7.4793E-01 | 6.4012E-01 | -2.2439E-01 |
| 8 | -1.901 | -2.4873E-01 | 1.27E-01 | -2.7495E-02 | 4.0972E-02 |
| 9 | -2.9655 | -2.0204E-01 | 2.3778E-01 | -1.1258E-01 | 2.7122E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.42 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.18 | mm | 0.0334 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.25 | mm | 0.058 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
