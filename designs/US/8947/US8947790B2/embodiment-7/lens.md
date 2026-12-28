# Miniature camera lens, 5 elements, 3.56 mm, f/2

- lens: US8947790B2/embodiment-7
- source: US8947790B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- f_number: 2
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.56 mm at f/2, with a half field of
39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.463 | 0.522 | 1.543 / 56.5 | element 1, asphere |
| 2 | 2.571 | 0.092 | air | asphere |
| 3 | infinity | -0.04 | air | stop |
| 4 | 1.92 | 0.245 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.002 | 0.43 | air | asphere |
| 6 | -7.289 | 0.377 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.457 | 0.526 | air | asphere |
| 8 | -20.744 | 0.362 | 1.614 / 25.6 | element 4, asphere |
| 9 | 16.031 | 0.07 | air | asphere |
| 10 | 2.002 | 0.956 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.508 | 0.45 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.193 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.0033892 | -8.1325E-03 | 9.1263E-02 | -2.1414E-01 | 3.2029E-01 | -2.2055E-01 | 4.3839E-02 | 2.3345E-02 |
| 2 | -30 | -9.9656E-02 | -7.3385E-02 | 7.5846E-01 | -1.4211E+00 | 1.2591E+00 | -4.404E-01 | -8.6199E-03 |
| 4 | -8.1468 | -2.2497E-01 | 3.2347E-02 | 6.6094E-01 | -1.1921E+00 | 9.7593E-01 | -3.3986E-01 | -3.0375E-02 |
| 5 | -1.9941 | -6.0058E-02 | -1.7403E-02 | 2.7069E-01 | -9.401E-02 | -1.7265E-01 | 1.6754E-01 | -4.5365E-10 |
| 6 | -14.767 | -9.0219E-02 | -1.7383E-01 | -2.2241E-01 | 2.1177E+00 | -5.0416E+00 | 5.2256E+00 | -1.8872E+00 |
| 7 | -7.1288 | -9.092E-02 | -6.4426E-02 | -5.7845E-01 | 1.9204E+00 | -2.6704E+00 | 1.7421E+00 | -4.0295E-01 |
| 8 | -30 | 3.0849E-01 | -5.7413E-01 | 5.4682E-01 | -3.8122E-01 | 1.5436E-01 | -3.1792E-02 | 2.6307E-03 |
| 9 | -0.99567 | 1.2123E-01 | -1.6223E-01 | 8.6654E-02 | -3.8279E-02 | 1.237E-02 | -2.1491E-03 | 1.4402E-04 |
| 10 | -2.4829 | -3.3028E-01 | 2.0134E-01 | -7.2059E-02 | 1.6718E-02 | -2.43E-03 | 1.9987E-04 | -7.0845E-06 |
| 11 | -3.2763 | -1.5022E-01 | 8.5475E-02 | -3.8586E-02 | 1.133E-02 | -1.9635E-03 | 1.7934E-04 | -6.599E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0142 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.36 | mm | 0.0429 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 33.68 | mm | 0.269 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.68 | mm | 0.0934 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.67 | mm | 0.117 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -35.26 | mm | 0.282 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
