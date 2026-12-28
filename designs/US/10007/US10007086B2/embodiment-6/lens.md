# Wide-angle lens, 8 elements, 2.21 mm, f/2.12

- lens: US10007086B2/embodiment-6
- source: US10007086B2
- example: Embodiment 6, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.21
- f_number: 2.12
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and electronic device". It has 8 elements and 4 aspheric surfaces.
The focal length is 2.21 mm at f/2.12, with a half field of 50.9 degrees.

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
- Half field: 50.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.714 | 0.8 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.953 | 1.932 | air | asphere |
| 3 | 10.671 | 0.6 | 1.806 / 40.6 | element 2 |
| 4 | 2.568 | 0.275 | air |  |
| 5 | 3.186 | 2.933 | 1.923 / 20.9 | element 3 |
| 6 | 7.374 | 0.208 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.655 | 3.952 | 1.729 / 54.5 | element 4 |
| 9 | -3.121 | 0.092 | air |  |
| 10 | -2.904 | 0.6 | 1.959 / 17.5 | element 5 |
| 11 | -6.327 | 0.1 | air |  |
| 12 | 21.8 | 1.594 | 1.806 / 40.6 | element 6 |
| 13 | -15.129 | 0.1 | air |  |
| 14 | 21.192 | 1.497 | 1.729 / 54.5 | element 7 |
| 15 | -20.487 | 0.1 | air |  |
| 16 | 6.522 | 0.918 | 1.544 / 55.9 | element 8, asphere |
| 17 | 46.605 | 1.5 | air | asphere |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 1.002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0.23855 | 4.3117E-04 | -3.4852E-05 | -4.7295E-07 | 3.1645E-08 | -5.8589E-10 |
| 2 | -0.68821 | 2.2987E-03 | 2.1671E-04 | -2.7854E-06 | -1.4195E-05 | -1.3224E-16 |
| 16 | -1.5379 | -4.2532E-03 | 2.0428E-04 | -8.467E-06 | -2.0028E-06 | -1.0912E-07 |
| 17 | -98.984 | -2.2967E-03 | 9.5647E-05 | 7.3793E-05 | -1.3764E-05 | 4.8879E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21 | mm | 0.00884 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.05 | mm | 0.0404 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.55 | mm | 0.0364 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.4 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.12 | mm | 0.049 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.3 | mm | 0.0904 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 14.51 | mm | 0.116 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 13.82 | mm | 0.111 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
