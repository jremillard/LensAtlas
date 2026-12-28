# Zoom lens, 13 elements, 4.368 to 20.984 mm, f/3.87 to 5.8

- lens: US8964302B2/example-7
- source: US8964302B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.368 to 20.984
- f_number: 3.87 to 5.8
- half_field_deg: 43.05 to 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus having zoom lens". It
has 13 elements and 10 aspheric surfaces. The focal length is 4.368 to 20.984 mm at f/3.87 to 5.8,
with a half field of 43.05 to 10 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 4.368 | 3.866 | 43.05 | 0.359 | 7.463 | 10 | 3.407 |
| 2 | 9.574 | 4.294 | 21.6 | 4.969 | 2.853 | 6.507 | 6.9 |
| 3 | 20.984 | 5.8 | 10 | 7.522 | 0.3 | 2 | 11.407 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.974 | 0.5 | 2.00069 / 25.46 | element 1 |
| 2 | 8.715 | 1.889 | air |  |
| 3 | infinity | 7.6 | 2.001 / 29.13 |  |
| 4 | infinity | 0.1 | air |  |
| 5 | 18.943 | 2.021 | 1.61881 / 63.85 | element 2, asphere |
| 6 | -24.261 | 0.1 | air |  |
| 7 | 24.076 | 1.741 | 1.72903 / 54.04 | element 3 |
| 8 | -30.54 | d8 | air | asphere |
| 9 | -13.97 | 0.5 | 1.88202 / 37.22 | element 4, asphere |
| 10 | 6 | 0.766 | air | asphere |
| 11 | -12.404 | 0.4 | 1.91082 / 35.25 | element 5 |
| 12 | 9.891 | 1.176 | 1.94595 / 17.98 | element 6 |
| 13 | -20.677 | d13 | air |  |
| 14 | 11.671 | 1.133 | 1.59201 / 67.02 | element 7, asphere |
| 15 | -26.983 | 0.2 | air | asphere |
| 16 | infinity | d16 | air | stop |
| 17 | 7.202 | 1.947 | 1.72903 / 54.04 | element 8, asphere |
| 18 | -149.117 | 0.4 | 1.84666 / 23.78 | element 9 |
| 19 | 12.34 | 0.5 | air |  |
| 20 | 10.346 | 1.5 | 1.497 / 81.61 | element 10 |
| 21 | -160.93 | d21 | air | asphere |
| 22 | -11.662 | 0.5 | 2.0033 / 28.27 | element 11 |
| 23 | 13.896 | 1.401 | air |  |
| 24 | 45.174 | 1.779 | 1.52559 / 56.46 | element 12, asphere |
| 25 | -9.67 | 2.3 | air |  |
| 26 | 14.908 | 2.278 | 1.51633 / 64.14 | element 13 |
| 27 | -17.442 | 1.4 | air | asphere |
| 28 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.5 | air |  |
| 30 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 31 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -6.0732E-05 | 1.183E-07 | 4.6125E-08 | -3.2493E-10 |
| 8 | 0 | -3.8247E-05 | 6.5393E-07 | 2.0848E-08 | 4.6391E-11 |
| 9 | 0 | 2.1874E-04 | -1.6383E-05 | 1.237E-06 | 4.0204E-08 |
| 10 | 0 | -7.0155E-04 | -3.9893E-05 | 2.4528E-06 | 1.7584E-07 |
| 14 | 0 | 7.2264E-05 | -7.7639E-05 | 1.3825E-05 | -8.1474E-07 |
| 15 | 0 | 2.6138E-04 | -7.4701E-05 | 1.3628E-05 | -8.2796E-07 |
| 17 | 0 | 1.917E-04 | 4.1483E-06 | 3.004E-07 | 4.365E-09 |
| 21 | 0 | 1.406E-03 | 3.5662E-05 | -9.398E-07 | 2.0156E-07 |
| 24 | 0 | -1.3448E-04 | -3.128E-05 | 1.9014E-06 | -6.303E-08 |
| 27 | 0 | 3.9939E-04 | -2.6108E-05 | 1.8907E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.368 | mm | 0.0175 | printed | TABLE-US-00007 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 2.7675 | mm | 0.0111 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.05 deg, position 1 | 3.44 | mm | 0.0688 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.574 | mm | 0.0383 | printed | TABLE-US-00007 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 2.7671 | mm | 0.0111 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 20.984 | mm | 0.0839 | printed | TABLE-US-00007 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 2.766 | mm | 0.0111 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `bf_3` (calculated 2.75011): printed FB equals the air-converted tabulated
  spaces; the paraxial focus from the rounded data differs by about 0.015 at tele.
