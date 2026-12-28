# Miniature camera lens, 5 elements, 4.05 mm, f/2.35

- lens: US9874720B2/embodiment-8
- source: US9874720B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 2.35
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 4.05 mm at f/2.35, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.467 | 0.516 | 1.544 / 55.9 | element 1, asphere |
| 2 | 16.705 | -0.001 | air | asphere |
| 3 | infinity | 0.046 | air | stop |
| 4 | -30.202 | 0.23 | 1.639 / 23.5 | element 2, asphere |
| 5 | 3.865 | 0.275 | air | asphere |
| 6 | 21.016 | 0.353 | 1.639 / 23.5 | element 3, asphere |
| 7 | -20.57 | 0.634 | air | asphere |
| 8 | 4.434 | 0.434 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.55 | 0.31 | air | asphere |
| 10 | 1.616 | 0.79 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.499 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7176 | 1.0448E-01 | -5.7505E-02 | 8.3519E-02 | -1.9767E-01 | 1.4725E-01 | -6.2689E-02 | -1.6835E-02 |
| 2 | -90 | -1.8731E-01 | 4.0362E-01 | -4.2358E-01 | 2.9514E-01 | -4.8274E-01 | 5.656E-01 | -2.8763E-01 |
| 4 | -90 | -1.7331E-01 | 6.3574E-01 | -4.0759E-01 | -7.7476E-01 | 2.1229E+00 | -1.9259E+00 | 6.0436E-01 |
| 5 | -30.69 | -3.9935E-03 | 4.6459E-01 | -1.2196E+00 | 3.067E+00 | -5.4701E+00 | 5.6807E+00 | -2.4295E+00 |
| 6 | 90 | -1.9372E-01 | 1.0723E-01 | -3.7569E-01 | 9.6879E-01 | -1.6133E+00 | 1.5718E+00 | -5.3975E-01 |
| 7 | -26.176 | -1.3359E-01 | -1.0344E-02 | 1.5628E-01 | -4.284E-01 | 6.8465E-01 | -5.2614E-01 | 1.8792E-01 |
| 8 | -30.443 | -3.4965E-02 | 2.5686E-02 | -1.1966E-01 | 1.3477E-01 | -8.4816E-02 | 2.7249E-02 | -3.3318E-03 |
| 9 | -59.043 | 3.4456E-02 | -5.9695E-02 | 2.9831E-02 | -1.062E-02 | 2.7247E-03 | -4.0503E-04 | 2.4167E-05 |
| 10 | -17.769 | -7.7629E-02 | 3.0829E-03 | 7.0914E-03 | -1.7832E-03 | 1.3672E-04 | 2.9414E-06 | -6.0969E-07 |
| 11 | -8.5133 | -4.4041E-02 | 9.0785E-03 | -3.2398E-03 | 8.0156E-04 | -1.2422E-04 | 1.1017E-05 | -4.0003E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.92 | mm | 0.0234 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.35 | mm | 0.0428 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.32 | mm | 0.131 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.32 | mm | 0.0826 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 27.71 | mm | 0.222 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
