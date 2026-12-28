# Wide-angle lens, 4 elements, 2.11 mm, f/2.15

- lens: US8817387B2/example-5
- source: US8817387B2
- example: Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.11
- f_number: 2.15
- half_field_deg: 83
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and 3
aspheric surfaces. The focal length is 2.11 mm at f/2.15, with a half field of 83 degrees.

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
- Half field: 83.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.62 | 0.88 | 1.593 / 68.6 | element 1 |
| 2 | 1.97 | 2 | air |  |
| 3 | -7.44 | 2.9 | 1.531 / 56 | element 2, asphere |
| 4 | -2.59 | 0.33 | air | asphere |
| 5 | infinity | 0.06 | air | stop |
| 6 | 11.24 | 2.2 | 1.618 / 63.4 | element 3, asphere |
| 7 | -1.66 | 0.6 | 1.847 / 23.8 | element 4 |
| 8 | -3.05 | 0.4 | air |  |
| 9 | infinity | 0.8 | 1.516 / 64.1 |  |
| 10 | infinity | 3.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -0.5 | -1.844E-02 | 7.22E-04 | -1.094E-03 | 8.869E-05 |
| 4 | -5 | -2.486E-02 | 2.156E-03 | 1E-04 | 0 |
| 6 | -0.85 | 6.933E-03 | -3.864E-03 | 1.831E-03 | -2.011E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.11 | mm | 0.00844 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.2 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
