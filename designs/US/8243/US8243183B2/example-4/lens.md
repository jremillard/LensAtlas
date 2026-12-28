# Zoom lens, 11 elements, 4.35 to 20.46 mm, f/3.66 to 5.36

- lens: US8243183B2/example-4
- source: US8243183B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.35 to 20.46
- f_number: 3.66 to 5.36
- half_field_deg: 44 to 10.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image pickup apparatus". It has 11 elements
and 6 aspheric surfaces. The focal length is 4.35 to 20.46 mm at f/3.66 to 5.36, with a half field
of 44 to 10.51 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.35 | 3.66 | 44 | 1.24 | 8.27 | 8.95 | 2.7 | 3.17 |
| 2 | 9.96 | 5.13 | 20.105 | 6.45 | 3.06 | 5.77 | 6.96 | 2.1 |
| 3 | 20.46 | 5.36 | 10.505 | 8.51 | 1 | 0.2 | 12.53 | 2.1 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.265 | 0.6 | 2.00069 / 25.46 | element 1 |
| 2 | 7.334 | 3.85 | air |  |
| 3 | infinity | 8.65 | 1.84666 / 23.78 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 29.359 | 3.3 | 1.6779 / 55.34 | element 2, asphere |
| 6 | -10.534 | d6 | air | asphere |
| 7 | -12.163 | 0.48 | 1.83481 / 42.71 | element 3, asphere |
| 8 | 38.152 | 0.16 | air | asphere |
| 9 | 71.455 | 1.45 | 1.92286 / 20.88 | element 4 |
| 10 | -12.037 | 0.49 | 1.883 / 40.76 | element 5 |
| 11 | 39.225 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.818 | 3.04 | 1.52542 / 55.78 | element 6, asphere |
| 14 | -14.294 | 0.1 | air | asphere |
| 15 | 26.683 | 2.9 | 1.497 / 81.54 | element 7 |
| 16 | -6.359 | 0.5 | 1.65844 / 50.88 | element 8 |
| 17 | -9.946 | 0.1 | air |  |
| 18 | 8.346 | 2 | 1.497 / 81.54 | element 9 |
| 19 | -22.947 | 0.48 | 2.00069 / 25.46 | element 10 |
| 20 | 4.4 | d20 | air |  |
| 21 | -57.291 | 1.8 | 1.84666 / 23.78 | element 11 |
| 22 | -11.803 | d22 | air |  |
| 23 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -5.88336E-05 | 1.52215E-06 | -1.2035E-08 | 0 |
| 6 | 0.204 | 9.91349E-05 | 1.39733E-06 | 4.39213E-09 | -4.01287E-11 |
| 7 | 0 | 3.13817E-05 | 2.04146E-08 | 0 | 0 |
| 8 | 0 | -1.85162E-04 | 1.00049E-06 | 0 | 0 |
| 13 | 0 | -4.31729E-04 | -3.90485E-06 | 0 | 0 |
| 14 | 0 | 3.91453E-04 | -3.66052E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.35 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 4.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.0 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 9.96 | mm | 0.0398 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 3.63 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 20.46 | mm | 0.0818 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 3.63 | mm | 0.0145 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful values** `bf_2` (calculated 3.64573), `bf_3` (calculated 3.65352): printed BF is a
  nominal value (rounded d spaces); paraxial focus differs by a few hundredths.
