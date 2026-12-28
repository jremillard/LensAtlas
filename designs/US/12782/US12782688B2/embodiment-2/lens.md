# Wide-angle lens, 9 elements, 6.18 mm, f/1.6

- lens: US12782688B2/embodiment-2
- source: US12782688B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.18
- f_number: 1.6
- half_field_deg: 51.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 9 elements and 8 aspheric surfaces.
The focal length is 6.18 mm at f/1.6, with a half field of 51.5 degrees.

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
- Half field: 51.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -201.4075 | 0.95 | 1.497 / 81.6 | element 1 |
| 2 | 5.1473 | 2.283 | air |  |
| 3 | -21.0249 | 1.218 | 1.661 / 20.3 | element 2, asphere |
| 4 | 100 | 1.079 | air | asphere |
| 5 | infinity | 0.339 | air | stop |
| 6 | 66.6667 | 0.95 | 1.847 / 23.8 | element 3 |
| 7 | -52.8744 | 1.457 | air |  |
| 8 | -70.0919 | 2.157 | 1.729 / 54.7 | element 4 |
| 9 | -9.434 | -1.219 | air |  |
| 10 | infinity | 3.071 | air |  |
| 11 | 40.683 | 2.464 | 1.64 / 60.2 | element 5 |
| 12 | -14.9379 | 1.318 | air |  |
| 13 | 22.3156 | 4.481 | 1.544 / 56 | element 6, asphere |
| 14 | -6.8163 | 0.03 | 1.485 / 53.2 | element 7, asphere |
| 15 | -6.8163 | 0.963 | 1.697 / 16.3 | element 8, asphere |
| 16 | 164.037 | 1.968 | air | asphere |
| 17 | 9.8559 | 2.269 | 1.697 / 16.3 | element 9, asphere |
| 18 | 10.3679 | 1 | air | asphere |
| 19 | infinity | 0.9 | 1.517 / 64.2 |  |
| 20 | infinity | 1.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 31.1574 | 6.131E-04 | 2.689E-04 | -9.516E-05 | 1.747E-05 | -1.722E-06 | 8.489E-08 | -1.551E-09 |
| 4 | 90 | 7.517E-04 | 4.008E-04 | -1.52E-04 | 2.904E-05 | -2.926E-06 | 1.388E-07 | -2.13E-09 |
| 13 | 13.1944 | -1.131E-04 | 9.27E-06 | -7.595E-07 | 2.47E-08 | -4.357E-10 | 0 | 0 |
| 14 | 0.497908 | 2.405E-03 | -2.527E-04 | 1.944E-05 | -7.194E-07 | 1.323E-08 | -8.386E-11 | 0 |
| 15 | 0.497908 | 2.405E-03 | -2.527E-04 | 1.944E-05 | -7.194E-07 | 1.323E-08 | -8.386E-11 | 0 |
| 16 | 90 | -6.731E-04 | 1.215E-05 | 3.295E-07 | 2.387E-08 | -1.833E-09 | 2.047E-11 | 0 |
| 17 | -11.4417 | -1.84E-03 | -3.652E-05 | 1.02E-06 | 6.996E-08 | -1.391E-09 | -3.622E-11 | -3.075E-13 |
| 18 | -13.5967 | -1.374E-03 | -4.042E-05 | 3.053E-06 | -2.855E-08 | -2.237E-09 | 8.053E-11 | -1.058E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.18 | mm | 0.0247 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.08 | mm | 0.0806 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -26.2 | mm | 0.21 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.96 | mm | 0.28 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.73 | mm | 0.118 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.37 | mm | 0.139 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.15 | mm | 0.0812 | printed | TABLE-US-00003 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -9.37 | mm | 0.075 | printed | TABLE-US-00003 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 101.49 | mm | 0.812 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
