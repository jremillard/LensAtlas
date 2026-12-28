# Wide-angle lens, 6 elements, 0.93 mm

- lens: US12085693B2/example-4
- source: US12085693B2
- example: Example 4, TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.93
- f_number: not given
- half_field_deg: 82.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ZHEJIANG SUNNY OPTICAL CO., LTD from the patent "Optical lens group". It has 6
elements and 9 aspheric surfaces. The focal length is 0.93 mm, with a half field of 82.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 82.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.1947 | 0.2735 | 1.54 / 55.9 | element 1, conic |
| 2 | 0.8764 | 0.4964 | air | asphere |
| 3 | 2.564 | 0.2071 | 1.55 / 56.1 | element 2, asphere |
| 4 | 1.3513 | 0.2094 | air | asphere |
| 5 | -10.9468 | 1.0098 | 1.81 / 46.6 | element 3 |
| 6 | -1.3288 | -0.0725 | air |  |
| 7 | infinity | 0.0945 | air | stop in the patent, stop |
| 8 | 1.2811 | 0.4996 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -1.144 | 0.022 | air | 8 in the patent, asphere |
| 10 | -1.8536 | 0.2149 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 1.8427 | 0.1422 | air | 10 in the patent, asphere |
| 12 | 1.3189 | 0.3282 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 2.0355 | 0.1786 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.5449 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 6.9583 | 0 | 0 | 0 | 0 | 0 |
| 2 | -0.5518 | 6.4486E-03 | 8.5476E-02 | 0 | 0 | 0 |
| 3 | 6.7437 | -5.7288E-01 | 3.8785E-01 | -3.8428E-02 | -1.8778E-01 | -4.8017E-19 |
| 4 | 4.2689 | -2.2557E-01 | 1.3383E+00 | -2.0807E+00 | 9.355E+00 | -2.9518E-20 |
| 8 | -1.22 | 3.8657E-02 | -7.6026E-02 | 4.2342E-01 | -7.2253E-01 | -3.0234E-20 |
| 9 | 0.2541 | -8.3376E-02 | 9.5725E-01 | -1.4862E+00 | 1.0355E+00 | -2.9838E-20 |
| 10 | -30.9966 | -1.8455E-01 | 5.7499E-01 | -2.4403E+00 | 3.292E+00 | -2.9991E-20 |
| 11 | 2.3453 | 3.422E-01 | -9.3028E-03 | -1.5429E+00 | 1.9658E+00 | -2.9318E-20 |
| 12 | -13.3112 | -2.9788E-01 | 3.4869E-01 | 4.7714E-02 | -4.8604E-01 | -3.6599E-20 |
| 13 | -21.3745 | -3.9058E-01 | 2.4138E-01 | -6.3265E-02 | -3.5567E-02 | -5.7854E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.93 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.01 | mm | 0.0161 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.56 | mm | 0.0445 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.79 | mm | 0.0143 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00010 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.35 | mm | 0.0108 | printed | TABLE-US-00010 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 5.9 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.5 deg | 1.2 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
