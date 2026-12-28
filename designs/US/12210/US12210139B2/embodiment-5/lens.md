# Wide-angle lens, 10 elements, 6.26 mm, f/1.69

- lens: US12210139B2/embodiment-5
- source: US12210139B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.69
- half_field_deg: 50.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system and
image capturing unit". It has 10 elements and 2 aspheric surfaces. The focal length is 6.26 mm at
f/1.69, with a half field of 50.3 degrees.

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
- Half field: 50.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 250 | 0.933 | 1.806 / 40.7 | element 1, asphere |
| 2 | 6.1539 | 2.06 | air | asphere |
| 3 | 89.0586 | 2.021 | 2.001 / 25.4 | element 2 |
| 4 | -9.788 | -0.319 | air |  |
| 5 | infinity | 0.61 | air | stop |
| 6 | -7.2315 | 2.083 | 1.749 / 35 | element 3 |
| 7 | 12.458 | 0.005 | 1.514 / 38.8 | element 4 |
| 8 | 12.458 | 4.77 | 1.613 / 58.6 | element 5 |
| 9 | -7.2968 | 0.1 | air |  |
| 10 | 32.9179 | 2.908 | 1.729 / 54.7 | element 6 |
| 11 | -15.9672 | -1.054 | air |  |
| 12 | infinity | 1.154 | air |  |
| 13 | 14.9149 | 4.697 | 1.729 / 54.7 | element 7 |
| 14 | -9.7571 | 0.005 | 1.514 / 38.8 | element 8 |
| 15 | -9.7571 | 0.8 | 2.001 / 25.4 | element 9 |
| 16 | 10.2765 | 1.294 | air |  |
| 17 | 10.8936 | 5.07 | 1.772 / 49.6 | element 10 |
| 18 | 36.2421 | 1 | air |  |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 0.963 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -99 | 2.54279E-03 | -1.75851E-04 | 7.954E-06 | -1.81525E-07 | 1.39344E-09 |
| 2 | -0.893978 | 4.3388E-03 | -5.37005E-05 | -7.5059E-06 | 1.71748E-06 | -4.93481E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.9 | mm | 0.0712 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.27 | mm | 0.0662 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.12 | mm | 0.121 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 8.8 | mm | 0.0704 | printed | TABLE-US-00012 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 18.55 | mm | 0.148 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
