# Wide-angle lens, 10 elements, 5.79 mm, f/1.52

- lens: US12782688B2/embodiment-4
- source: US12782688B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.79
- f_number: 1.52
- half_field_deg: 54.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN INDUSTRIAL OPTICS CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 10 elements and 8 aspheric surfaces.
The focal length is 5.79 mm at f/1.52, with a half field of 54.3 degrees.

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
- Half field: 54.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.9795 | 3.1 | 1.697 / 56.2 | element 1 |
| 2 | 4.915 | 1.818 | air |  |
| 3 | infinity | 0.114 | air |  |
| 4 | 76.9231 | 2.996 | 1.697 / 16.3 | element 2, asphere |
| 5 | -49.4969 | -0.081 | air | asphere |
| 6 | infinity | 0.474 | air | stop |
| 7 | -9.8254 | 3.193 | 1.847 / 23.8 | element 3 |
| 8 | -63.5194 | 0.005 | 1.55 / 43.9 | element 4 |
| 9 | -63.5194 | 1.529 | 1.804 / 46.6 | element 5 |
| 10 | -11.9584 | -0.784 | air |  |
| 11 | infinity | 0.834 | air |  |
| 12 | 12.1808 | 3.524 | 1.804 / 46.6 | element 6 |
| 13 | -21.2946 | 1.028 | air |  |
| 14 | 24.2363 | 4.438 | 1.544 / 56 | element 7, asphere |
| 15 | -8.9099 | 0.03 | 1.485 / 53.2 | element 8, asphere |
| 16 | -8.9099 | 0.798 | 1.697 / 16.3 | element 9, asphere |
| 17 | 47.3018 | 1.001 | air | asphere |
| 18 | 18.9164 | 1.738 | 1.639 / 23.5 | element 10, asphere |
| 19 | -66.6667 | 1 | air | asphere |
| 20 | infinity | 0.9 | 1.517 / 64.2 |  |
| 21 | infinity | 4.158 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 95 | -1.209E-03 | 1.346E-04 | -6.569E-05 | 1.396E-05 | -1.566E-06 | 8.459E-08 | -1.635E-09 |
| 5 | -41.2203 | -1.274E-03 | 3.623E-04 | -1.388E-04 | 2.756E-05 | -2.858E-06 | 1.382E-07 | -2.046E-09 |
| 14 | 13.8198 | -4.975E-04 | 3.86E-06 | -6.471E-07 | 2.264E-08 | -4.221E-10 | 0 | 0 |
| 15 | 0.876278 | 6.548E-04 | -2.161E-04 | 1.724E-05 | -7.494E-07 | 1.601E-08 | -1.139E-10 | 0 |
| 16 | 0.876278 | 6.548E-04 | -2.161E-04 | 1.724E-05 | -7.494E-07 | 1.601E-08 | -1.139E-10 | 0 |
| 17 | -90 | -1.412E-03 | 1.948E-06 | 1.995E-07 | 2.038E-08 | -2.019E-09 | 4.14E-11 | 0 |
| 18 | -45.6731 | -2.367E-03 | -6.037E-05 | 2.496E-07 | 6.202E-08 | 4.543E-10 | -1.255E-11 | -3.683E-13 |
| 19 | 48.664 | -1.269E-03 | -4.2E-05 | 2.076E-06 | -1.23E-08 | -7.995E-10 | 4.271E-11 | -6.367E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.79 | mm | 0.0232 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.7 | mm | 0.0616 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 43.62 | mm | 0.349 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.11 | mm | 0.113 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 18.08 | mm | 0.145 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.11 | mm | 0.0809 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 12.57 | mm | 0.101 | printed | TABLE-US-00009 or the text next to it |
| f_element9 | focal length of element 9 in air |  | -10.69 | mm | 0.0855 | printed | TABLE-US-00009 or the text next to it |
| f_element10 | focal length of element 10 in air |  | 23.26 | mm | 0.186 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
