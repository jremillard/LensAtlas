# Wide-angle lens, 8 elements, 3.89 mm, f/1.4

- lens: US12481131B2/embodiment-3
- source: US12481131B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 1.4
- half_field_deg: 53.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 4 aspheric surfaces. The focal length
is 3.89 mm at f/1.4, with a half field of 53.2 degrees.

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
- Half field: 53.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.94 | 1 | 1.734 / 51.5 | element 1 |
| 2 | 4.16 | 2.238 | air |  |
| 3 | 10.09 | 3.108 | 1.686 / 18.4 | element 2, asphere |
| 4 | 21.77 | 1.267 | air | asphere |
| 5 | -7.89 | 3.641 | 1.729 / 54.7 | element 3 |
| 6 | -7.3 | 0.302 | air |  |
| 7 | infinity | -0.202 | air | stop |
| 8 | 15.8 | 2.356 | 1.804 / 46.6 | element 4 |
| 9 | -5.54 | 0.005 | 1.55 / 43.9 |  |
| 10 | -5.54 | 0.6 | 1.741 / 27.8 | element 5 |
| 11 | 23.3 | 0.1 | air |  |
| 12 | 8.07 | 2.387 | 1.729 / 54.7 | element 6 |
| 13 | -17.36 | 1.393 | air |  |
| 14 | 16.8 | 1.043 | 1.66 / 20.4 | element 7, asphere |
| 15 | 21.64 | 1.212 | air | asphere |
| 16 | -9.46 | 0.7 | 1.959 / 17.5 | element 8 |
| 17 | -14.61 | 1 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 1.157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 4.49014 | 4.204785E-04 | 5.8725037E-05 | -9.7643387E-06 | 1.0145394E-06 | -5.409815E-08 | 1.0469959E-09 |
| 4 | 43.341 | 2.070181E-03 | 6.8394532E-05 | -7.039394E-06 | 2.1627955E-06 | -1.7648604E-07 | 1.0758146E-09 |
| 14 | 11.5111 | 1.9869302E-03 | -5.8785357E-05 | -1.0462156E-05 | -1.0356228E-07 | 2.3945367E-09 | 0 |
| 15 | 27.7343 | 4.842187E-03 | -1.944822E-05 | 1.5288607E-06 | -1.5592507E-06 | 3.7378191E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.94 | mm | 0.0555 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.74 | mm | 0.198 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 37.09 | mm | 0.297 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.37 | mm | 0.043 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.87 | mm | 0.063 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 104.83 | mm | 0.839 | printed | TABLE-US-00006 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -29.99 | mm | 0.24 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.99 | mm | 0.0479 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
