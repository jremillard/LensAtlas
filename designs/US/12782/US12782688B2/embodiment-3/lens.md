# Wide-angle lens, 10 elements, 6.26 mm, f/1.64

- lens: US12782688B2/embodiment-3
- source: US12782688B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 1.64
- half_field_deg: 50.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 10 elements and 8 aspheric surfaces.
The focal length is 6.26 mm at f/1.64, with a half field of 50.9 degrees.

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
- Half field: 50.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.517 / 64.2 | element 1 |
| 2 | 4.4346 | 2.107 | air |  |
| 3 | infinity | 0.375 | air |  |
| 4 | -26.0568 | 2.427 | 1.656 / 21.3 | element 2, asphere |
| 5 | -11.3869 | 0.36 | air | asphere |
| 6 | infinity | 2.824 | air | stop |
| 7 | -29.6606 | 0.95 | 1.808 / 22.7 | element 3 |
| 8 | 79.0023 | 0.005 | 1.55 / 43.9 | element 4 |
| 9 | 79.0023 | 2.307 | 1.755 / 52.3 | element 5 |
| 10 | -12.1474 | -0.974 | air |  |
| 11 | infinity | 1.075 | air |  |
| 12 | 26.5027 | 2.857 | 1.729 / 54.7 | element 6 |
| 13 | -18.2676 | 0.1 | air |  |
| 14 | 23.2303 | 4.472 | 1.544 / 55.9 | element 7, asphere |
| 15 | -6.6388 | 0.03 | 1.485 / 53.2 | element 8, asphere |
| 16 | -6.6658 | 0.936 | 1.656 / 21.3 | element 9, asphere |
| 17 | 27.7138 | 1.613 | air | asphere |
| 18 | 12.1405 | 3.65 | 1.656 / 21.3 | element 10, asphere |
| 19 | 20.2627 | 1 | air | asphere |
| 20 | infinity | 0.9 | 1.517 / 64.2 |  |
| 21 | infinity | 2.136 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 47.6443 | -5.309E-04 | 1.688E-05 | -1.508E-05 | 4.634E-06 | -7.117E-07 | 5.389E-08 | -1.592E-09 |
| 5 | 8.1352 | -1.874E-04 | 2.571E-04 | -8.455E-05 | 1.674E-05 | -1.829E-06 | 1.055E-07 | -2.441E-09 |
| 14 | 12.6773 | -3.104E-04 | 1.142E-05 | -9.18E-07 | 2.762E-08 | -3.848E-10 | 0 | 0 |
| 15 | 0.0745165 | 2.183E-03 | -2.605E-04 | 2.012E-05 | -7.665E-07 | 1.395E-08 | -9.074E-11 | 0 |
| 16 | 0.0745165 | 2.157E-03 | -2.553E-04 | 1.956E-05 | -7.39E-07 | 1.334E-08 | -8.607E-11 | 0 |
| 17 | -26.1448 | -1.335E-03 | 1.768E-05 | -3.229E-07 | 3.323E-08 | -1.526E-09 | 2.094E-11 | 0 |
| 18 | -4.51149 | -2.29E-03 | 2.334E-05 | -2.499E-06 | 1.269E-07 | -1.053E-09 | -3.538E-11 | 1.971E-13 |
| 19 | -25.3449 | -8.969E-04 | -5.741E-06 | 5.763E-07 | 1.13E-08 | -1.661E-09 | 7.285E-11 | -1.195E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.58 | mm | 0.0686 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.93 | mm | 0.231 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.58 | mm | 0.213 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.1 | mm | 0.113 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 15.24 | mm | 0.122 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 10.03 | mm | 0.0802 | printed | TABLE-US-00006 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -8.1 | mm | 0.0648 | printed | TABLE-US-00006 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 39.19 | mm | 0.314 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
