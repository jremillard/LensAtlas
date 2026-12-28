# Wide-angle lens, 6 elements, 3.47 mm, f/1.54

- lens: US12613395B2/embodiment-5
- source: US12613395B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 1.54
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 3.47 mm at f/1.54, with
a half field of 70 degrees.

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
| 1 | 33.2766 | 0.7 | 1.806 / 40.7 | element 1, asphere |
| 2 | 6.8929 | 3.3 | air | asphere |
| 3 | 41.7735 | 0.7 | 1.619 / 63.9 | element 2, asphere |
| 4 | 4.6829 | 2.018 | air | asphere |
| 5 | 8.6079 | 5 | 1.821 / 24.1 | element 3, asphere |
| 6 | 15.0219 | 0.681 | air | asphere |
| 7 | infinity | -0.063 | air | stop |
| 8 | infinity | 5 | 1.619 / 63.9 | element 4, asphere |
| 9 | -6.0575 | 0.309 | air | asphere |
| 10 | infinity | 0.296 | air |  |
| 11 | 5.9776 | 3.555 | 1.619 / 63.9 | element 5, asphere |
| 12 | -6.8484 | 0.106 | air | asphere |
| 13 | -6.1324 | 2.251 | 1.821 / 24.1 | element 6, asphere |
| 14 | 200 | 1.609 | air | asphere |
| 15 | infinity | 0.9 | 1.517 / 64.2 |  |
| 16 | infinity | 2.737 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 14.0637 | 1.03307E-03 | -4.27228E-05 | 9.31663E-07 | -1.01963E-08 | 4.50427E-11 |
| 2 | -0.80694 | 1.82272E-03 | -1.3609E-05 | 1.09724E-06 | -1.1409E-07 | 3.65124E-09 |
| 3 | 0 | 2.05855E-03 | -3.60718E-04 | 2.2603E-05 | -6.64834E-07 | 7.32687E-09 |
| 4 | -1.50724 | 4.52277E-03 | -4.58972E-04 | 2.72774E-05 | -2.97092E-08 | -1.50237E-08 |
| 5 | 0.806815 | 7.35544E-04 | -5.16986E-07 | -1.60549E-06 | 1.36219E-07 | -3.37366E-09 |
| 6 | 0 | 4.90616E-03 | 1.42814E-04 | 1.15956E-05 | -3.23849E-06 | 1.21488E-07 |
| 8 | 0 | 4.08677E-03 | 5.71805E-05 | -2.20581E-07 | -1.31464E-06 | 4.89535E-08 |
| 9 | -0.289641 | -2.7167E-04 | 1.92462E-05 | -1.91988E-06 | 1.35599E-08 | 2.59959E-09 |
| 11 | -0.424288 | -2.41022E-04 | 3.34984E-05 | -2.50529E-06 | 9.63023E-08 | -2.29171E-09 |
| 12 | -1.20132 | -2.42557E-03 | 4.97685E-04 | -4.07427E-05 | 1.90118E-06 | -3.69375E-08 |
| 13 | -2.09753 | 1.20481E-04 | 2.23866E-04 | -2.78994E-05 | 1.73056E-06 | -3.92414E-08 |
| 14 | 0 | 3.86482E-03 | -4.81748E-05 | -2.86601E-06 | 4.74341E-07 | -1.02499E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.91 | mm | 0.0873 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.59 | mm | 0.0687 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 18.17 | mm | 0.145 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 9.79 | mm | 0.0783 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.77 | mm | 0.0462 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.21 | mm | 0.0577 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
