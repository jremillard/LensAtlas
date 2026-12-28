# Wide-angle lens, 9 elements, 5.82 mm, f/1.65

- lens: US12782688B2/embodiment-8
- source: US12782688B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.82
- f_number: 1.65
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 9 elements and 8 aspheric surfaces.
The focal length is 5.82 mm at f/1.65, with a half field of 52.5 degrees.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20 | 1.01 | 1.572 / 57.5 | element 1 |
| 2 | 4.2581 | 1.778 | air |  |
| 3 | infinity | 0.324 | air |  |
| 4 | -15.8644 | 1.555 | 1.697 / 16.3 | element 2, asphere |
| 5 | -14.9154 | 0.378 | air | asphere |
| 6 | infinity | -0.054 | air | stop |
| 7 | 28.6692 | 0.95 | 1.805 / 25.5 | element 3 |
| 8 | 13.2215 | 1.729 | air |  |
| 9 | 354.6948 | 3.075 | 1.804 / 46.6 | element 4 |
| 10 | -9.434 | -1.264 | air |  |
| 11 | infinity | 2.778 | air |  |
| 12 | -100 | 2.353 | 1.772 / 49.6 | element 5 |
| 13 | -11.2766 | 0.796 | air |  |
| 14 | 19.6418 | 4.59 | 1.544 / 56 | element 6, asphere |
| 15 | -8.7731 | 0.03 | 1.485 / 53.2 | element 7, asphere |
| 16 | -8.7731 | 1.165 | 1.697 / 16.3 | element 8, asphere |
| 17 | 21.0901 | 1.591 | air | asphere |
| 18 | 7.2392 | 3.152 | 1.566 / 37.4 | element 9, asphere |
| 19 | 12.0748 | 1 | air | asphere |
| 20 | infinity | 0.9 | 1.517 / 64.2 |  |
| 21 | infinity | 1.158 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 21.2542 | -3.446E-04 | 2.4E-04 | -7.982E-05 | 1.601E-05 | -1.658E-06 | 8.538E-08 | -1.551E-09 |
| 5 | -6.48573 | -7.415E-04 | 4.326E-04 | -1.655E-04 | 3.216E-05 | -3.143E-06 | 1.388E-07 | -2.13E-09 |
| 14 | 9.12006 | -2.83E-04 | 1.247E-05 | -8.557E-07 | 2.685E-08 | -4.03E-10 | 0 | 0 |
| 15 | 1.31829 | 1.232E-03 | -2.465E-04 | 1.965E-05 | -7.22E-07 | 1.285E-08 | -7.955E-11 | 0 |
| 16 | 1.31829 | 1.232E-03 | -2.465E-04 | 1.965E-05 | -7.22E-07 | 1.285E-08 | -7.955E-11 | 0 |
| 17 | -25.4555 | -1.052E-03 | 1.245E-05 | 3.991E-07 | 2.858E-08 | -1.72E-09 | 1.986E-11 | 0 |
| 18 | -7.71619 | -1.829E-04 | -5.985E-05 | 3.953E-07 | 7.64E-08 | -6.065E-10 | -3.124E-11 | -2.03E-13 |
| 19 | -17.1818 | 4.989E-04 | -6.52E-05 | 2.2E-06 | -2.246E-08 | -1.274E-09 | 1.021E-10 | -2.349E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.82 | mm | 0.0233 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.68 | mm | 0.0774 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 213.75 | mm | 1.71 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.33 | mm | 0.251 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.47 | mm | 0.0918 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 16.26 | mm | 0.13 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.82 | mm | 0.0946 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.75 | mm | 0.07 | printed | TABLE-US-00021 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 25.85 | mm | 0.207 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
