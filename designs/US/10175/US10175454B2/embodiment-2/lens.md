# Wide-angle lens, 6 elements, 2.52 mm, f/2.45

- lens: US10175454B2/embodiment-2
- source: US10175454B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.52
- f_number: 2.45
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN Precision Co., Ltd. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 2.52 mm at f/2.45, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -194.88 | 2.034 | 1.545 / 56.1 | element 1, asphere |
| 2 | 4.535 | 4.487 | air | asphere |
| 3 | 95.607 | 8.476 | 1.584 / 28.2 | element 2, asphere |
| 4 | -14.1 | 0.783 | air | asphere |
| 5 | 5.536 | 1.918 | 1.544 / 56 | element 3, asphere |
| 6 | -4.97 | 0.103 | air | asphere |
| 7 | infinity | 0.02 | air | stop |
| 8 | 5.323 | 0.518 | 1.669 / 19.5 | element 4, asphere |
| 9 | 2.024 | 0.168 | air | asphere |
| 10 | 4.457 | 1.152 | 1.515 / 56.5 | element 5, asphere |
| 11 | -3.918 | 2.169 | air | asphere |
| 12 | -5.307 | 0.5 | 1.559 / 40.4 | element 6, asphere |
| 13 | 7.288 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.064 | 2.0784E-04 | -7.5806E-07 | -1.0914E-09 | 1.7267E-11 | 0 | 0 | 0 |
| 2 | -0.41276 | -7.1941E-04 | 4.9096E-05 | -1.6885E-06 | 6.8456E-08 | 0 | 0 | 0 |
| 3 | 96.042 | -1.994E-03 | 3.6526E-05 | -1.757E-06 | 5.8412E-08 | -4.2527E-10 | 0 | 0 |
| 4 | -3.8877 | -2.1748E-03 | 5.1077E-04 | -6.0015E-05 | 2.5902E-06 | 7.0353E-09 | 0 | 0 |
| 5 | -19.417 | 1.0044E-02 | -3.5063E-03 | 7.9047E-04 | -1.8205E-04 | 0 | 0 | 0 |
| 6 | -19.864 | 9.0805E-03 | -1.1585E-02 | -2.2294E-03 | 2.2422E-03 | -3.3813E-04 | -7.8272E-06 | 0 |
| 8 | 13.044 | -4.9119E-02 | 1.8217E-02 | -3.9926E-02 | 2.0728E-02 | -4.395E-03 | 0 | 0 |
| 9 | -2.8383 | -6.2562E-02 | 6.6494E-02 | -6.3068E-02 | 2.5444E-02 | -3.3988E-03 | -1.5553E-04 | 0 |
| 10 | 2.9652 | -1.9916E-02 | 2.6946E-02 | 5.2778E-03 | -2.8732E-02 | 2.1958E-02 | -6.8355E-03 | 7.6596E-04 |
| 11 | -10.587 | -1.4898E-02 | 9.7278E-03 | -4.4032E-04 | 2.799E-03 | -2.3766E-03 | 1.241E-03 | -2.1975E-04 |
| 12 | 3.2887 | -4.7163E-02 | 2.5386E-02 | -1.0651E-02 | 3.19E-03 | -6.0364E-04 | 6.2912E-05 | -2.6045E-06 |
| 13 | -10.824 | -3.8404E-02 | 1.4447E-02 | -4.3961E-03 | 8.6908E-04 | -1.0736E-04 | 7.2823E-06 | -2.0836E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.52 | mm | 0.0101 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.1 | mm | 0.0648 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 21.65 | mm | 0.173 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.14 | mm | 0.0411 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.21 | mm | 0.0417 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.25 | mm | 0.034 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
