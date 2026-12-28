# Wide-angle lens, 4 elements, 3.37 mm, f/2.4

- lens: US10698176B2/example-2
- source: US10698176B2
- example: Example 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.37
- f_number: 2.4
- half_field_deg: 60.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and 6
aspheric surfaces. The focal length is 3.37 mm at f/2.4, with a half field of 60.6 degrees.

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
- Half field: 60.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28 | 0.4 | 1.5348 / 55.7 | element 1 |
| 2 | 1.842 | 0.83 | air |  |
| 3 | -50.695 | 2.61 | 1.5348 / 55.7 | element 2, asphere |
| 4 | -7.741 | -0.076 | air | asphere |
| 5 | infinity | 0.997 | air | stop |
| 6 | 2.475 | 1.75 | 1.5348 / 55.7 | element 3, asphere |
| 7 | -2.165 | 0.079 | air | asphere |
| 8 | -3.481 | 0.4 | 1.6503 / 21.5 | element 4, asphere |
| 9 | 21.924 | 0.6 | air | asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 11 | infinity | 4.194 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.08E-02 | -1.498E-03 | -1.69E-03 | 3.998E-04 |
| 4 | 0.02257 | -3.692E-02 | 1.013E-02 | -3.402E-03 | 7.643E-04 |
| 6 | 0 | -2.456E-02 | 4.517E-03 | -9.884E-04 | 1.009E-04 |
| 7 | -0.3293 | 7.163E-03 | 9.16E-03 | -2.902E-03 | 3.874E-04 |
| 8 | 0 | -3.772E-02 | 2.307E-02 | -6.6E-03 | 7.088E-04 |
| 9 | 0 | -2.508E-02 | 1.272E-02 | -2.944E-03 | 2.822E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.37 | mm | 0.0135 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.706 | mm | 0.0296 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.73 | mm | 0.134 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.486 | mm | 0.0199 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.591 | mm | 0.0367 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: stop.
