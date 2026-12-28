# Wide-angle lens, 17 elements, 18.959 mm, f/2

- lens: US12326546B2/example-1
- source: US12326546B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.959
- f_number: 2
- half_field_deg: 48.77
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Imaging
optical system, image capture device, and camera system". It has 17 elements and 5 aspheric
surfaces. The focal length is 18.959 mm at f/2, with a half field of 48.77 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.7651 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.0299 | 3.9026 | 1.48749 / 70.4 | element 1 |
| 2 | 90.0793 | 0.2 | air |  |
| 3 | 31.9756 | 1 | 1.90043 / 37.4 | element 2 |
| 4 | 13.55 | 6.7991 | air |  |
| 5 | 41.4826 | 0.8 | 1.497 / 81.6 | element 3 |
| 6 | 18.6399 | 4.4408 | air |  |
| 7 | 120.7997 | 1 | 1.59282 / 68.6 | element 4 |
| 8 | 35.1437 | 3.4125 | air |  |
| 9 | 499.2054 | 7.8 | 1.95375 / 32.3 | element 5 |
| 10 | -33.6069 | 3.4502 | air |  |
| 11 | -11.3322 | 2.7 | 1.58699 / 59.5 | element 6, asphere |
| 12 | -16.3463 | 1 | air | asphere |
| 13 | infinity | 2.6 | air | stop |
| 14 | 41.5436 | 11.0102 | 1.56732 / 42.8 | element 7 |
| 15 | -33.2295 | 1.2637 | air |  |
| 16 | 133.8122 | 0.9 | 1.90366 / 31.3 | element 8 |
| 17 | 16.4159 | 0.01 | 1.56732 / 42.8 | element 9 |
| 18 | 16.4159 | 7.9973 | 1.55032 / 75.5 | element 10 |
| 19 | -47.2077 | 6.2095 | air |  |
| 20 | 163.1193 | 6.6596 | 1.55332 / 71.7 | element 11, asphere |
| 21 | -26.0283 | 1.8 | air | asphere |
| 22 | 729.2344 | 4.0336 | 1.86966 / 20 | element 12 |
| 23 | -42.4102 | 0.01 | 1.56732 / 42.8 | element 13 |
| 24 | -42.4102 | 1.2 | 1.68948 / 31 | element 14 |
| 25 | 28.6912 | 6.5896 | air | asphere |
| 26 | 72.1809 | 6.4601 | 1.497 / 81.6 | element 15 |
| 27 | -34.3506 | 0.01 | 1.56732 / 42.8 | element 16 |
| 28 | -34.3506 | 1 | 1.92286 / 20.9 | element 17 |
| 29 | -98.3044 | 16.728879 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.745363 | 1.9743E-04 | -3.68772E-07 | 8.10452E-10 | 0 |
| 12 | -0.230226 | 1.69146E-04 | -1.82702E-07 | 2.57163E-10 | 6.84747E-13 |
| 20 | 0 | -1.56398E-06 | -1.92797E-08 | -2.50221E-10 | 6.56774E-13 |
| 21 | 0 | 1.56292E-05 | -1.22398E-07 | 2.23585E-10 | -5.01208E-13 |
| 25 | 0 | -6.57382E-06 | 1.01928E-07 | -2.92812E-10 | 2.78089E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.9594 | mm | 0.0758 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 16.7412 | mm | 0.067 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 48.7651 deg | 19.716 | mm | 0.394 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
