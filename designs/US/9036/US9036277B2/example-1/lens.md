# Wide-angle lens, 5 elements, 2.32 mm, f/2.2

- lens: US9036277B2/example-1
- source: US9036277B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.32
- f_number: 2.2
- half_field_deg: 85
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OPTICAL LOGIC INC. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 2.32 mm at f/2.2, with a half field of 85 degrees.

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
| 1 | 26.566 | 0.6 | 1.535 / 56.1 | element 1, asphere |
| 2 | 3.109 | 1.272 | air | asphere |
| 3 | 4.375 | 0.6 | 1.535 / 56.1 | element 2, asphere |
| 4 | 1.806 | 1.957 | air | asphere |
| 5 | 3.396 | 1.316 | 1.535 / 56.1 | element 3, asphere |
| 6 | -4.285 | 0.877 | air | stop, asphere |
| 7 | 3.485 | 1.6 | 1.535 / 56.1 | element 4, asphere |
| 8 | -1.888 | 0.1 | air | asphere |
| 9 | -1.747 | 0.35 | 1.634 / 23.9 | element 5, asphere |
| 10 | -14.142 | 0.7 | air | asphere |
| 11 | infinity | 0.7 | 1.517 / 64.1 |  |
| 12 | infinity | 1.484 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -3.355E-04 | 1.813E-05 |
| 2 | 0 | 4.435E-03 | 1.144E-03 |
| 3 | 0 | -4.839E-02 | 3.532E-03 |
| 4 | 0 | -7.57E-02 | 5.541E-03 |
| 5 | 0 | -1.551E-02 | -2.427E-03 |
| 6 | 0 | -2.195E-02 | 1.849E-03 |
| 7 | 0 | -2.487E-02 | -2.233E-03 |
| 8 | 0 | 1.784E-02 | 2.153E-03 |
| 9 | 0 | 4.608E-02 | -3.862E-04 |
| 10 | 0 | 2.056E-02 | -6.426E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.32 | mm | 0.00928 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.64 | mm | 0.0531 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.26 | mm | 0.0501 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.18 | mm | 0.0254 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
