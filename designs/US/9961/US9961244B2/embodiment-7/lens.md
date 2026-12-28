# Miniature camera lens, 7 elements, 5.13 mm, f/1.9

- lens: US9961244B2/embodiment-7
- source: US9961244B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.13
- f_number: 1.9
- half_field_deg: 30.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
system, image capturing device and electronic device". It has 7 elements and 14 aspheric surfaces.
The focal length is 5.13 mm at f/1.9, with a half field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.105 | 1 | 1.53 / 55.8 | element 1, asphere |
| 2 | 3.756 | 2.991 | air | asphere |
| 3 | -8.092 | 3.254 | 1.639 / 23.5 | element 2, asphere |
| 4 | -7.264 | 1.059 | air | asphere |
| 5 | 5.67 | 2.405 | 1.544 / 55.9 | element 3, asphere |
| 6 | -8.174 | -0.31 | air | asphere |
| 7 | infinity | 1.094 | air | stop |
| 8 | 14.601 | 0.8 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.366 | 0.141 | air | asphere |
| 10 | 3.516 | 2.479 | 1.544 / 55.9 | element 5, asphere |
| 11 | -13.979 | 1.729 | air | asphere |
| 12 | 9.349 | 0.837 | 1.544 / 55.9 | element 6, asphere |
| 13 | 9.368 | 0.055 | air | asphere |
| 14 | 2.901 | 0.886 | 1.544 / 55.9 | element 7, asphere |
| 15 | 2.466 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.651 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 3.489 | -5.8202E-04 | -1.7751E-06 | -1.6208E-07 | 4.7185E-08 | 0 | 0 |
| 2 | 0.14337 | -1.815E-03 | -1.0954E-04 | -1.0477E-05 | -5.0536E-09 | 0 | 0 |
| 3 | 4.7516 | -1.1464E-03 | 1.8406E-05 | -8.3274E-06 | 2.2411E-06 | 0 | 0 |
| 4 | 0.18182 | -1.8667E-04 | 4.9024E-05 | 3.3486E-07 | 3.1282E-07 | 0 | 0 |
| 5 | -0.70172 | 7.1658E-05 | -5.1612E-05 | 4.0968E-06 | -1.8407E-06 | 0 | 0 |
| 6 | 2.492 | -1.4624E-03 | 7.1064E-05 | -1.244E-05 | 6.2432E-07 | 0 | 0 |
| 8 | -44.675 | -1.948E-02 | 3.0001E-03 | -3.8059E-04 | 2.7214E-05 | 0 | 0 |
| 9 | -3.4984 | -4.1534E-03 | 1.1575E-03 | -1.9334E-05 | -6.8603E-06 | 0 | 0 |
| 10 | -2.9888 | -8.05E-04 | 5.7401E-04 | 8.483E-05 | -1.5474E-05 | 0 | 0 |
| 11 | -8.5636 | -5.6254E-03 | 5.3667E-04 | 1.3975E-05 | -1.1252E-06 | 0 | 0 |
| 12 | 6.4837 | 3.975E-03 | -8.1801E-03 | 1.8143E-03 | -3.3514E-04 | 3.8429E-05 | -1.6331E-06 |
| 13 | 9.8209 | -1.718E-03 | -8.7975E-03 | 2.0929E-03 | -2.8224E-04 | 2.195E-05 | -6.681E-07 |
| 14 | -3.5716 | -2.7046E-02 | 5.8595E-04 | 8.2891E-04 | -1.6423E-04 | 1.3225E-05 | -3.7007E-07 |
| 15 | -0.90513 | -4.4989E-02 | 7.2715E-03 | -8.3594E-04 | 5.351E-05 | -1.9589E-06 | 4.9281E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.13 | mm | 0.0205 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.93 | mm | 0.0954 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 43.87 | mm | 0.351 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.55 | mm | 0.0524 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.53 | mm | 0.0362 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.43 | mm | 0.0434 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 512.86 | mm | 4.1 | printed | TABLE-US-00018 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -106.69 | mm | 0.854 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
