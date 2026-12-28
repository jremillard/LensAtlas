# Wide-angle lens, 9 elements, 6.29 mm, f/1.66

- lens: US12782688B2/embodiment-5
- source: US12782688B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.29
- f_number: 1.66
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 9 elements and 8 aspheric surfaces.
The focal length is 6.29 mm at f/1.66, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 212.7259 | 2.359 | 1.617 / 53.9 | element 1 |
| 2 | 4.6711 | 1.805 | air |  |
| 3 | infinity | 0.022 | air |  |
| 4 | 41.9988 | 3.052 | 1.697 / 16.3 | element 2, asphere |
| 5 | -52.3872 | -0.062 | air | asphere |
| 6 | infinity | 0.406 | air | stop |
| 7 | -11.105 | 3.09 | 1.805 / 25.5 | element 3 |
| 8 | 179.9611 | 0.1 | air |  |
| 9 | 37.9997 | 1.725 | 1.804 / 46.6 | element 4 |
| 10 | -14.8387 | -0.655 | air |  |
| 11 | infinity | 0.705 | air |  |
| 12 | 12.5103 | 3.473 | 1.772 / 49.6 | element 5 |
| 13 | -14.1294 | 0.199 | air |  |
| 14 | -90.9091 | 4.526 | 1.544 / 56 | element 6, asphere |
| 15 | -6.1957 | 0.03 | 1.485 / 53.2 | element 7, asphere |
| 16 | -6.1957 | 0.929 | 1.66 / 20.4 | element 8, asphere |
| 17 | 306.5627 | 1.347 | air | asphere |
| 18 | 23.3886 | 1.56 | 1.639 / 23.5 | element 9, asphere |
| 19 | -213.6451 | 1 | air | asphere |
| 20 | infinity | 0.9 | 1.517 / 64.2 |  |
| 21 | infinity | 4.481 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 51.4122 | -1.006E-03 | 1.377E-04 | -6.555E-05 | 1.396E-05 | -1.565E-06 | 8.451E-08 | -1.635E-09 |
| 5 | -78.4455 | -1.215E-03 | 3.812E-04 | -1.425E-04 | 2.778E-05 | -2.857E-06 | 1.382E-07 | -2.046E-09 |
| 14 | 90 | -5.162E-04 | 5.745E-06 | -5.581E-07 | 2.21E-08 | -3.98E-10 | 0 | 0 |
| 15 | 0.286119 | 1.253E-03 | -2.236E-04 | 1.808E-05 | -7.287E-07 | 1.484E-08 | -9.577E-11 | 0 |
| 16 | 0.286119 | 1.253E-03 | -2.236E-04 | 1.808E-05 | -7.287E-07 | 1.484E-08 | -9.577E-11 | 0 |
| 17 | 83.72 | -1.37E-03 | 5.514E-06 | 1.827E-07 | 1.814E-08 | -1.774E-09 | 3.079E-11 | 0 |
| 18 | -72.3153 | -2.59E-03 | -6.087E-05 | 4.196E-07 | 7.741E-08 | -1.298E-10 | -9.222E-12 | -7.111E-13 |
| 19 | 90 | -1.604E-03 | -3.671E-05 | 2.294E-06 | -1.379E-08 | -1.176E-09 | 6.257E-11 | -9.909E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.29 | mm | 0.0252 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.77 | mm | 0.0622 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 33.89 | mm | 0.271 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.9 | mm | 0.103 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 13.47 | mm | 0.108 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.11 | mm | 0.0729 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 12 | mm | 0.096 | printed | TABLE-US-00012 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -9.19 | mm | 0.0735 | printed | TABLE-US-00012 or the text next to it |
| f_element9 | focal length of element 9 in air |  | 33.1 | mm | 0.265 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
