# Camera lens, 10 elements, 30.24 mm, f/3.5

- lens: US12078781B2/example-5
- source: US12078781B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 30.24
- f_number: 3.5
- half_field_deg: 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 30.24 mm at f/3.5, with a half field of
24.3 degrees.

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
- Half field: 24.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -76.1348 | 1.73 | 1.9515 / 29.83 | element 1, asphere |
| 2 | 15.0001 | 3.19 | air | asphere |
| 3 | 18.0725 | 2.84 | 1.92286 / 20.88 | element 2 |
| 4 | -66.041 | 3 | air |  |
| 5 | infinity | 4.2 | air | stop |
| 6 | -13.0001 | 1.44 | 1.9515 / 29.83 | element 3, asphere |
| 7 | -16.5923 | 1.06 | air | asphere |
| 8 | -38.7778 | 1 | 1.92286 / 18.9 | element 4 |
| 9 | 24.2741 | 5.39 | 1.497 / 81.54 | element 5 |
| 10 | -12.3773 | 0.1 | air |  |
| 11 | 321.0749 | 4.67 | 1.804 / 46.53 | element 6 |
| 12 | -15 | 1.5 | air |  |
| 13 | 105.7274 | 2.87 | 2.1042 / 17.02 | element 7 |
| 14 | -48.1042 | 0.71 | 1.91082 / 35.25 | element 8 |
| 15 | 15.5506 | 11.99 | air |  |
| 16 | 72.8761 | 1.1 | 1.804 / 46.53 | element 9 |
| 17 | 25.7022 | 4.05 | 1.48749 / 70.24 | element 10 |
| 18 | -183.2984 | 21.3 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 0.018224 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.795008E-04 | -1.2768788E-05 | 2.2581673E-07 | -1.4474178E-09 | -3.4512091E-11 | 7.5137553E-13 | -4.0449003E-15 |
| 2 | 0 | 4.9649727E-04 | -1.2408547E-05 | 1.4782551E-07 | 1.1413604E-09 | -4.7074741E-11 | -6.2725959E-13 | 1.9481145E-14 |
| 6 | 0 | 2.97010703E-04 | -7.3623094E-07 | -3.6350826E-08 | -1.3747205E-09 | 1.7369773E-11 | 2.0405753E-13 | -3.7613652E-15 |
| 7 | 0 | 4.5267274E-04 | 8.733422E-07 | -2.5119411E-08 | -1.0133429E-09 | 1.0990016E-11 | 8.4017708E-14 | -1.782763E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.24 | mm | 0.121 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
