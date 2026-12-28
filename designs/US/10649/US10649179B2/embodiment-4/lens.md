# Wide-angle lens, 6 elements, 1.77 mm, f/2.4

- lens: US10649179B2/embodiment-4
- source: US10649179B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.77
- f_number: 2.4
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.77 mm at f/2.4, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.318 | 0.28 | 1.545 / 56.1 | element 1, asphere |
| 2 | 1.885 | 0.591 | air | asphere |
| 3 | infinity | -0.383 | air |  |
| 4 | 0.862 | 0.465 | 1.582 / 30.2 | element 2, asphere |
| 5 | 1.279 | 0.29 | air | asphere |
| 6 | infinity | 0.018 | air | stop |
| 7 | 9.593 | 0.469 | 1.534 / 55.9 | element 3, asphere |
| 8 | -2.024 | 0.089 | air | asphere |
| 9 | 2.865 | 0.524 | 1.545 / 56.1 | element 4, asphere |
| 10 | -1.166 | 0.099 | air | asphere |
| 11 | -0.625 | 0.27 | 1.66 / 20.4 | element 5, asphere |
| 12 | -1.255 | 0.315 | air | asphere |
| 13 | 1.079 | 0.773 | 1.544 / 56 | element 6, asphere |
| 14 | 1.088 | 0.45 | air | asphere |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.8488E-01 | -1.6235E-01 | 7.4425E-02 | -2.3042E-02 | 4.2203E-03 | -3.3296E-04 | 0 |
| 2 | -25.038 | 1.0572E-01 | 3.2892E-01 | -1.3769E-01 | -3.8753E-02 | 5.6968E-03 | 4.9449E-03 | 0 |
| 4 | -2.5648 | -3.8153E-02 | 2.6363E-01 | 1.5027E+00 | -3.0127E+00 | 1.6102E+00 | 0 | 0 |
| 5 | -39.36 | 2.2321E+00 | -1.3243E+01 | 7.1932E+01 | -2.0259E+02 | 2.4148E+02 | 0 | 0 |
| 7 | -90 | -2.4425E-01 | 1.6361E-01 | -5.9417E+00 | 1.9564E+01 | -3.2067E+01 | 0 | 0 |
| 8 | -36.221 | -1.8935E+00 | 5.3206E+00 | -1.7236E+01 | 3.5471E+01 | -3.4817E+01 | 0 | 0 |
| 9 | -90 | -6.8478E-01 | 7.1244E-01 | -1.5332E+00 | 8.8018E+00 | -1.6266E+01 | 9.5887E+00 | 0 |
| 10 | -16.661 | -1.1984E+00 | 2.1423E+00 | 1.2697E+00 | -1.6061E+01 | 2.7444E+01 | -1.5469E+01 | 0 |
| 11 | -1.3824 | 5.2788E-02 | 2.5907E+00 | -3.7899E+00 | -7.2088E+00 | 2.0042E+01 | -1.3419E+01 | 0 |
| 12 | -5.6331 | -7.4019E-01 | 4.2653E+00 | -9.2112E+00 | 1.1092E+01 | -7.8849E+00 | 3.1315E+00 | -5.4534E-01 |
| 13 | -10.237 | -2.4818E-01 | 3.0055E-01 | -3.383E-01 | 2.3983E-01 | -9.3228E-02 | 1.8615E-02 | -1.5061E-03 |
| 14 | -6.3013 | -1.1252E-01 | 8.2989E-02 | -5.5403E-02 | 2.3862E-02 | -6.3738E-03 | 9.3319E-04 | -5.5305E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.77 | mm | 0.00708 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.86 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.22 | mm | 0.0258 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.27 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.67 | mm | 0.0614 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
