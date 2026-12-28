# Wide-angle lens, 5 elements, 2.82 mm, f/2.7

- lens: US9036277B2/example-3
- source: US9036277B2
- example: Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.82
- f_number: 2.7
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.82 mm at f/2.7, with a half field of 85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 3.343 | 0.638 | air | asphere |
| 3 | 3.903 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.813 | 1.556 | air | asphere |
| 5 | 4.338 | 1.135 | 1.535 / 56.1 | element 3, asphere |
| 6 | -5.834 | 0.853 | air | stop, asphere |
| 7 | 3.24 | 1.356 | 1.535 / 56.1 | element 4, asphere |
| 8 | -1.877 | 0.085 | air | asphere |
| 9 | -1.83 | 0.3 | 1.634 / 23.9 | element 5, asphere |
| 10 | -6.42 | 0.7 | air | asphere |
| 11 | infinity | 0.7 | 1.517 / 64.1 |  |
| 12 | infinity | 2.177 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -2.242E-03 | 1.294E-04 |
| 2 | 0 | 2.039E-03 | 5.002E-04 |
| 3 | 0 | -5.092E-02 | 3.136E-03 |
| 4 | 0 | -7.343E-02 | 4.92E-03 |
| 5 | 0 | -1.474E-02 | 9.732E-04 |
| 6 | 0 | -2.884E-02 | 4.104E-03 |
| 7 | 0 | -2.625E-02 | -2.489E-03 |
| 8 | 0 | 2.021E-02 | 2.992E-03 |
| 9 | 0 | 4.532E-02 | -2.776E-05 |
| 10 | 0 | 2.245E-02 | -6.487E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.82 | mm | 0.0113 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.19 | mm | 0.0655 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.03 | mm | 0.0562 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.14 | mm | 0.0331 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
