# Wide-angle lens, 5 elements, 2.13 mm, f/2.2

- lens: US10571660B2/embodiment-5
- source: US10571660B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.13
- f_number: 2.2
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.13 mm at f/2.2, with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air | stop |
| 2 | 1.288 | 0.327 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.504 | 0.179 | air | asphere |
| 4 | -8.302 | 0.362 | 1.511 / 56.8 | element 2, asphere |
| 5 | -1.547 | 0.223 | air | asphere |
| 6 | -0.473 | 0.271 | 1.669 / 19.5 | element 3, asphere |
| 7 | -0.644 | 0.03 | air | asphere |
| 8 | 1.268 | 0.222 | 1.669 / 19.5 | element 4, asphere |
| 9 | 0.667 | 0.03 | air | asphere |
| 10 | 0.595 | 0.446 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.195 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.466 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.98559 | -4.49E-01 | 8.3355E+00 | -1.2012E+02 | 9.4253E+02 | -4.2395E+03 | 1.0133E+04 | -1.0048E+04 |
| 3 | -55.328 | -1.7498E-02 | -3.3776E+00 | 1.7647E+01 | -7.3105E+01 | 1.4205E+02 | -1.3223E+02 | 8.6766E+01 |
| 4 | -68.97 | -2.1518E-01 | -7.1022E+00 | 5.7429E+01 | -3.1197E+02 | 8.1693E+02 | -9.0772E+02 | 3.4741E+02 |
| 5 | -18.365 | -9.1472E-01 | -2.3392E-01 | -2.8998E+00 | 1.9931E+01 | -3.8358E+01 | 3.0028E+01 | -8.1844E+00 |
| 6 | -2.4573 | -6.6745E-01 | -5.5249E+00 | 3.7948E+01 | -8.3454E+01 | 7.7365E+01 | -3.04E+01 | 4.0495E+00 |
| 7 | -1.8709 | -7.9434E-01 | 2.0191E+00 | -5.0517E+00 | 2.2733E+01 | -5.1827E+01 | 5.1039E+01 | -1.736E+01 |
| 8 | -7.0176 | -1.1222E+00 | 3.2949E+00 | -5.8892E+00 | 5.7294E+00 | -3.1527E+00 | 9.3611E-01 | -1.1425E-01 |
| 9 | -5.1196 | -8.2539E-01 | 1.8658E+00 | -2.5807E+00 | 1.9403E+00 | -7.8409E-01 | 1.5883E-01 | -1.2607E-02 |
| 10 | -4.8061 | -2.0392E-01 | 1.9965E-01 | -2.0693E-01 | 1.2776E-01 | -4.1455E-02 | 6.7079E-03 | -4.2938E-04 |
| 11 | -7.849 | 3.9592E-02 | -2.2527E-01 | 2.2652E-01 | -1.1518E-01 | 3.0891E-02 | -4.1233E-03 | 2.1562E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.13 | mm | 0.00852 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.65 | mm | 0.0292 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.34 | mm | 0.0587 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.47 | mm | 0.0198 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
