# Wide-angle lens, 8 elements, 2.27 mm, f/2

- lens: US10007086B2/embodiment-2
- source: US10007086B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.27
- f_number: 2
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 8 elements and 2 aspheric surfaces.
The focal length is 2.27 mm at f/2, with a half field of 68 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.04 | 1.037 | 1.804 / 46.6 | element 1 |
| 2 | 2.158 | 1.989 | air |  |
| 3 | -17.784 | 0.6 | 1.804 / 46.6 | element 2 |
| 4 | 4.748 | 0.134 | air |  |
| 5 | 7.469 | 2.548 | 1.959 / 17.5 | element 3 |
| 6 | -11.851 | 0.1 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 14.046 | 2.102 | 1.729 / 54.7 | element 4 |
| 9 | -4.571 | 0.1 | air |  |
| 10 | -6.343 | 0.6 | 1.959 / 17.5 | element 5 |
| 11 | 12.201 | 0.1 | air |  |
| 12 | 11.628 | 2.49 | 1.772 / 49.6 | element 6 |
| 13 | -8.425 | 0.1 | air |  |
| 14 | 7.078 | 1.901 | 1.729 / 54.7 | element 7 |
| 15 | 59.625 | 0.1 | air |  |
| 16 | 5.528 | 0.8 | 1.544 / 55.9 | element 8, asphere |
| 17 | 8.984 | 1.5 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 2.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 16 | 1.2214 | -6.106E-04 | 4.4153E-04 | -6.2052E-06 | -3.7246E-06 | 2.9846E-08 |
| 17 | 7.2932 | 3.2375E-03 | 1.9146E-04 | 9.6665E-05 | -1.2434E-05 | 4.6206E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.27 | mm | 0.00908 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.11 | mm | 0.0409 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.28 | mm | 0.0342 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.69 | mm | 0.0535 | printed | TABLE-US-00003 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.85 | mm | 0.0868 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 24.41 | mm | 0.195 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
