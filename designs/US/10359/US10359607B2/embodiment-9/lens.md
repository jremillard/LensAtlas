# Wide-angle lens, 5 elements, 3.08 mm, f/2.12

- lens: US10359607B2/embodiment-9
- source: US10359607B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.08
- f_number: 2.12
- half_field_deg: 48
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens assembly,
imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.08 mm at f/2.12, with a half field of 48 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.844 | 0.261 | 1.66 / 20.4 | element 1, asphere |
| 2 | 1.589 | 0.347 | air | asphere |
| 3 | infinity | 0.089 | air | stop |
| 4 | 6.26 | 0.639 | 1.544 / 56 | element 2, asphere |
| 5 | -2.051 | -0.031 | air | asphere |
| 6 | infinity | 0.3 | air |  |
| 7 | -100 | 0.25 | 1.669 / 19.5 | element 3, asphere |
| 8 | 5.622 | 0.308 | air | asphere |
| 9 | -2.617 | 0.89 | 1.544 / 56 | element 4, asphere |
| 10 | -0.951 | 0.578 | air | asphere |
| 11 | -17.098 | 0.599 | 1.559 / 40.4 | element 5, asphere |
| 12 | 1.413 | 0.4 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.399 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -18.319 | 4.7267E-01 | -6.5765E-01 | 1.3272E+00 | -1.936E+00 | 1.9476E+00 | -1.1216E+00 | 2.0674E-01 |
| 2 | -1.1137 | 2.7372E-01 | 1.1372E-01 | 3.8318E-01 | -2.5813E+00 | 1.1377E+01 | -2.0147E+01 | 1.3793E+01 |
| 4 | 8.7399 | -3.1697E-02 | 2.9586E-01 | -2.2565E+00 | 8.9185E+00 | -1.9832E+01 | 2.2593E+01 | -9.9267E+00 |
| 5 | 3.0765 | -1.6745E-01 | -1.5018E-01 | 1.8407E+00 | -6.4508E+00 | 1.2013E+01 | -1.19E+01 | 4.9416E+00 |
| 7 | 0 | -6.0923E-01 | 3.6588E-01 | -4.5766E-01 | 2.4222E+00 | -4.5693E+00 | 3.545E+00 | -9.6328E-01 |
| 8 | -15.985 | -3.9214E-01 | 1.1787E-01 | 2.2967E-01 | -7.7093E-02 | -1.406E-01 | 6.3936E-02 | 5.8149E-03 |
| 9 | -3.1731 | 6.088E-02 | -2.1053E-01 | 1.2598E-02 | 3.3256E-01 | -3.171E-01 | 1.1272E-01 | -1.4451E-02 |
| 10 | -1.4453 | 6.4124E-02 | -1.1934E-01 | 2.3761E-02 | 8.6615E-02 | -1.1115E-01 | 5.8285E-02 | -1.0758E-02 |
| 11 | 18.972 | 2.7722E-02 | -2.2042E-01 | 2.1524E-01 | -1.1417E-01 | 3.2718E-02 | -4.5633E-03 | 2.3585E-04 |
| 12 | -1.2441 | -1.9201E-01 | 7.6485E-02 | -2.0349E-02 | 3.3451E-03 | -3.2815E-04 | 1.7333E-05 | -3.6316E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.08 | mm | 0.0123 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -29.32 | mm | 0.235 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.95 | mm | 0.0636 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.31 | mm | 0.0185 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
