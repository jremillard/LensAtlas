# Wide-angle lens, 4 elements, 0.75 mm, f/2.7

- lens: US9798105B2/embodiment-1
- source: US9798105B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.75
- f_number: 2.7
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.75 mm at f/2.7, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.04 | 0.933 | 1.544 / 56 | element 1, asphere |
| 2 | 1.494 | 0.6 | air | asphere |
| 3 | -52.992 | 1.015 | 1.66 / 20.4 | element 2, asphere |
| 4 | 31.999 | 0.05 | air | asphere |
| 5 | infinity | 0.05 | air | stop |
| 6 | 0.816 | 0.756 | 1.544 / 56 | element 3, asphere |
| 7 | -0.432 | 0.05 | air | asphere |
| 8 | -1.307 | 0.306 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.062 | 0.1 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.1 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -25.529 | 2.8433E-02 | -2.6804E-03 | 7.1141E-05 | 7.6065E-06 |
| 2 | -19.265 | 1.0078E+00 | -1.5933E+00 | 2.1366E+00 | 0 |
| 3 | 50 | -4.3301E-01 | 6.3184E-01 | -1.8349E+00 | 2.1217E+00 |
| 4 | 50 | -1.5104E+00 | 1.1791E+01 | -8.8323E+01 | 3.7243E+02 |
| 6 | -5.7204 | -5.8782E-01 | 4.4975E+00 | -2.9208E+01 | 0 |
| 7 | -1.9948 | 9.7538E-01 | -1.0856E+01 | 3.1737E+01 | -4.7385E+01 |
| 8 | 1.3311 | 2.3818E-01 | -3.1403E+00 | -8.7568E+00 | 3.5807E+01 |
| 9 | -18.402 | -5.6427E-01 | 1.6136E+00 | -3.9347E+00 | 4.3086E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.75 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.45 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -30.09 | mm | 0.241 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.66 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.88 | mm | 0.00704 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
