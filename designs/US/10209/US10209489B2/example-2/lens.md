# Miniature camera lens, 6 elements, 5.45 mm, f/3

- lens: US10209489B2/example-2
- source: US10209489B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 3
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 5.45 mm at f/3, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.966 | 0.49 | 1.5348 / 55.7 | element 1, stop, asphere |
| 2 | -76.673 | 0.072 | air | asphere |
| 3 | 5.554 | 0.245 | 1.6422 / 22.4 | element 2, asphere |
| 4 | 2.186 | 0.499 | air | asphere |
| 5 | 19.784 | 0.757 | 1.5348 / 55.7 | element 3, asphere |
| 6 | -13.425 | 0.362 | air | asphere |
| 7 | 57.999 | 0.485 | 1.5348 / 55.7 | element 4, asphere |
| 8 | -2.392 | 0.515 | air | asphere |
| 9 | -2.228 | 0.824 | 1.5348 / 55.7 | element 5, asphere |
| 10 | -19.29 | 0.303 | air | asphere |
| 11 | -2.501 | 0.6 | 1.5348 / 55.7 | element 6, asphere |
| 12 | -54.473 | 0.1 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.541 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 6.809E-03 | 6.934E-03 | 8.236E-04 | 1.166E-02 | -9.922E-04 | -1.321E-04 | -8.559E-03 |
| 2 | 0 | -5.732E-02 | 2.081E-01 | -3.609E-01 | 3.959E-01 | -2.685E-01 | 9.526E-02 | -3.876E-02 |
| 3 | 0 | -1.603E-01 | 3.151E-01 | -4.628E-01 | 3.684E-01 | -1.572E-01 | 2.713E-02 | -3.508E-02 |
| 4 | 0 | -1.047E-01 | 1.495E-01 | -1.112E-01 | 1.755E-02 | 6.154E-02 | -5.294E-02 | 1.079E-02 |
| 5 | 0 | -4.861E-02 | -8.192E-04 | -2.736E-02 | 4.827E-02 | -4.508E-02 | 2.459E-02 | -4.701E-03 |
| 6 | 0 | -1.254E-01 | 1.722E-02 | -5.15E-02 | -7.986E-03 | 6.464E-02 | -4.465E-02 | 9.382E-03 |
| 7 | 0 | -7.612E-02 | 1.089E-01 | -1.806E-01 | 1.191E-01 | -3.306E-02 | -9.963E-05 | 8.961E-04 |
| 8 | 0 | 2.051E-02 | 7.945E-02 | -4.369E-02 | 1.408E-02 | -4.783E-03 | 7.967E-04 | 7.706E-06 |
| 9 | 0 | -7.66E-02 | 1.093E-01 | -5.506E-02 | 1.191E-02 | 4.317E-04 | -8.955E-04 | 1.681E-04 |
| 10 | 0 | -1.362E-01 | 8.733E-02 | -2.609E-02 | 2.7E-03 | 4.029E-04 | -1.214E-04 | 8.175E-06 |
| 11 | 0 | -5.338E-02 | 3.911E-02 | -7.816E-03 | 7.54E-04 | -3.865E-06 | -5.268E-06 | 2.073E-07 |
| 12 | 0 | 4.832E-03 | -5.184E-03 | 8.132E-04 | -2.51E-05 | -3.442E-06 | 2.691E-07 | -1.127E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.591 | mm | 0.0287 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.779 | mm | 0.0462 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 15.074 | mm | 0.121 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.307 | mm | 0.0345 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.791 | mm | 0.0383 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.922 | mm | 0.0394 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
