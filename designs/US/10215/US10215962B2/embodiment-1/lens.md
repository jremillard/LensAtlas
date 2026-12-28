# Wide-angle lens, 6 elements, 0.7 mm, f/2.22

- lens: US10215962B2/embodiment-1
- source: US10215962B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.7
- f_number: 2.22
- half_field_deg: 91
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 0.7 mm at f/2.22, with a half field of 91 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 91.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.672 | 0.961 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.792 | 2.28 | air | asphere |
| 3 | -14.865 | 1.25 | 1.66 / 20.4 | element 2, asphere |
| 4 | -2.718 | 0.37 | air | asphere |
| 5 | -1.943 | 1.5 | 1.639 / 23.5 | element 3, asphere |
| 6 | -1.537 | 0.403 | air | asphere |
| 7 | infinity | 0.05 | air | stop |
| 8 | -9.091 | 0.908 | 1.544 / 56 | element 4, asphere |
| 9 | -0.869 | 0.035 | air | asphere |
| 10 | -0.944 | 0.5 | 1.66 / 20.4 | element 5, asphere |
| 11 | -23.47 | 0.087 | air | asphere |
| 12 | 2.483 | 1.166 | 1.534 / 55.9 | element 6, asphere |
| 13 | -1.932 | 0.7 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.59 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.1534 | -5.4359E-03 | 3.2673E-04 | -8.272E-06 | 8.3524E-08 | 0 | 0 | 0 |
| 2 | -1.0282 | 5.2178E-02 | 2.8853E-03 | -1.2934E-03 | 0 | 0 | 0 | 0 |
| 3 | 73.781 | -3.6272E-02 | -5.6335E-03 | -7.2116E-03 | 7.9863E-03 | -1.5071E-03 | -5.2374E-06 | 0 |
| 4 | -0.69152 | 4.7104E-02 | -5.3896E-02 | 6.968E-02 | -4.3191E-02 | 1.4756E-02 | -7.1921E-04 | 0 |
| 5 | -10.762 | -3.4289E-02 | 7.5213E-02 | -5.7773E-02 | 3.0699E-02 | -9.13E-03 | 0 | 0 |
| 6 | -6.7412 | -7.593E-02 | 8.3208E-02 | -1.0242E-01 | 5.8868E-02 | -1.3259E-02 | 0 | 0 |
| 8 | -46.635 | 1.0227E-01 | -4.8501E-01 | 7.9699E-01 | -2.1284E+00 | 2.6588E-01 | 0 | 0 |
| 9 | -0.55896 | -2.3524E-02 | -3.6132E-02 | 1.4598E-01 | -5.5783E-01 | 6.4457E-01 | -5.9884E-01 | 0 |
| 10 | -1.1063 | -1.2098E-02 | -7.2382E-02 | 8.1596E-02 | -2.1025E-01 | 7.7681E-02 | -1.2843E-02 | 0 |
| 11 | 90 | 1.2659E-01 | -1.8601E-01 | 1.15E-01 | -5.0537E-02 | 1.6454E-02 | -2.6557E-03 | 1.8197E-04 |
| 12 | -4.6895 | 5.151E-02 | -1.6413E-01 | 1.8638E-01 | -1.5518E-01 | 8.2535E-02 | -2.3312E-02 | 2.8061E-03 |
| 13 | -1.0591 | -3.3389E-03 | -1.7928E-02 | 9.288E-03 | -9.3607E-03 | 7.7107E-03 | -3.704E-03 | 8.4709E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.72 | mm | 0.0378 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
