# Infrared lens, 7 elements, 4.03 mm, f/1.47

- lens: US10444471B2/embodiment-12
- source: US10444471B2
- example: Embodiment 12, TABLE-US-00033 in text.md
- type: infrared lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 1.47
- half_field_deg: 39.5
- wavelength_um: 0.945
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Image system lens assembly, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 4.03 mm at f/1.47, with a half field of 39.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.945 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.543 | air | stop |
| 2 | 1.802 | 0.778 | 1.565 / 30.2 | element 1, asphere |
| 3 | 5.33 | 0.026 | air | asphere |
| 4 | 3.724 | 0.211 | 1.643 / 19.3 | element 2, asphere |
| 5 | 2.75 | 0.216 | air | asphere |
| 6 | 5.76 | 0.285 | 1.643 / 19.3 | element 3, asphere |
| 7 | 8.023 | 0.265 | air | asphere |
| 8 | 55.498 | 0.49 | 1.565 / 30.2 | element 4, asphere |
| 9 | 34.495 | 0.253 | air | asphere |
| 10 | 6.691 | 0.256 | 1.643 / 19.3 | element 5, asphere |
| 11 | 8.918 | 0.213 | air | asphere |
| 12 | 4.937 | 0.46 | 1.643 / 19.3 | element 6, asphere |
| 13 | -4.133 | 0.39 | air | asphere |
| 14 | -3.165 | 0.227 | 1.616 / 23.5 | element 7, asphere |
| 15 | 2.617 | 0.3 | air | asphere |
| 16 | infinity | 0.3 | 1.508 / 64.2 |  |
| 17 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.37153 | 2.0786E-03 | 1.2547E-02 | -1.9681E-02 | 1.5743E-02 | -6.4771E-03 | 4.7303E-04 | 0 |
| 3 | 11.197 | -1.2073E-01 | 9.0657E-02 | -3.8142E-02 | -6.4085E-03 | 1.0669E-02 | -2.9733E-03 | 0 |
| 4 | 0.41482 | -1.1958E-01 | 6.1992E-02 | 2.9713E-02 | -5.5035E-02 | 3.1801E-02 | -5.579E-03 | 0 |
| 5 | 0.36442 | -1.2722E-02 | -7.7384E-02 | 1.3358E-01 | -1.2592E-01 | 4.7586E-02 | 0 | 0 |
| 6 | -32.9 | 1.0144E-02 | -7.4602E-02 | 4.7142E-02 | -4.306E-02 | -3.1865E-02 | 8.2042E-02 | -3.1227E-02 |
| 7 | -10.901 | -2.141E-02 | 4.7601E-03 | -1.0353E-01 | 2.3485E-01 | -2.9485E-01 | 2.1705E-01 | -5.93E-02 |
| 8 | -99 | -7.6493E-02 | 2.2964E-02 | -9.1881E-02 | 9.7758E-02 | -5.0742E-02 | 1.2569E-02 | 0 |
| 9 | 90 | -1.1174E-01 | 8.6164E-02 | -1.9607E-01 | 1.7758E-01 | -9.4195E-02 | 3.1289E-02 | -5.611E-03 |
| 10 | 3.0086 | -1.5859E-01 | 1.5162E-01 | -1.4574E-01 | 8.3808E-02 | -1.1894E-01 | 8.9652E-02 | -2.1607E-02 |
| 11 | -34.626 | -1.2572E-01 | -2.1019E-01 | 6.1541E-01 | -7.1763E-01 | 4.0447E-01 | -1.079E-01 | 1.0837E-02 |
| 12 | -31.334 | 1.4474E-01 | -4.9976E-01 | 4.0281E-01 | 5.0031E-03 | -3.1579E-01 | 2.9644E-01 | -1.3222E-01 |
| 13 | -4.6884 | 3.5858E-01 | -7.1477E-01 | 6.7386E-01 | -4.4227E-01 | 2.0374E-01 | -6.1095E-02 | 1.1078E-02 |
| 14 | -0.97093 | 1.5623E-02 | -3.3173E-01 | 3.0171E-01 | -1.1988E-01 | 2.5354E-02 | -2.7809E-03 | 1.0532E-04 |
| 15 | -14.472 | -1.1419E-01 | -3.3134E-02 | 8.142E-02 | -4.8803E-02 | 1.5854E-02 | -3.1317E-03 | 3.753E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 3.0107E-02 | -2.8231E-03 |
| 13 | -1.0926E-03 | 4.4748E-05 |
| 14 | 6.0632E-06 | -4.995E-07 |
| 15 | -2.5026E-05 | 7.0974E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00033 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00033 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -17.89 | mm | 0.143 | printed | TABLE-US-00033 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 30.27 | mm | 0.242 | printed | TABLE-US-00033 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -162.81 | mm | 1.3 | printed | TABLE-US-00033 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 39.88 | mm | 0.319 | printed | TABLE-US-00033 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.57 | mm | 0.0286 | printed | TABLE-US-00033 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
