# Wide-angle lens, 6 elements, 1.83 mm, f/2.15

- lens: US12761451B2/embodiment-1
- source: US12761451B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.83
- f_number: 2.15
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 1.83 mm at f/2.15, with a half field of 57 degrees.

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
- Half field: 57.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1383 | 0.586 | 1.544 / 56 | element 1, asphere |
| 2 | 0.8455 | 1.149 | air | asphere |
| 3 | infinity | -0.301 | air |  |
| 4 | 1.8093 | 1.148 | 1.614 / 25.6 | element 2, asphere |
| 5 | 2.8099 | 0.115 | air | asphere |
| 6 | infinity | 0.021 | air | stop |
| 7 | 5.337 | 0.944 | 1.544 / 56 | element 3, asphere |
| 8 | -285.2223 | 0.08 | air | asphere |
| 9 | infinity | -0.007 | air |  |
| 10 | 2.0829 | 0.784 | 1.544 / 56 | element 4, asphere |
| 11 | -1.8665 | 0.238 | air | asphere |
| 12 | -0.7616 | 0.459 | 1.66 / 20.4 | element 5, asphere |
| 13 | -1.7386 | 0.03 | air | asphere |
| 14 | 1.2824 | 1.239 | 1.544 / 56 | element 6, asphere |
| 15 | 5.1054 | 0.5 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.2 |  |
| 17 | infinity | 0.3 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.2 |  |
| 19 | infinity | 0.114 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.58511 | -2.9816205E-02 | 8.6477456E-03 | -9.9255836E-04 | 4.6499678E-05 | 0 | 0 | 0 |
| 2 | -0.84997 | -9.688823E-02 | -4.3844654E-03 | -5.7127446E-03 | 1.4484067E-02 | -3.2155432E-03 | 0 | 0 |
| 4 | -1.83851 | 1.9416733E-02 | -1.0706548E-02 | -1.816445E-03 | 2.3229559E-02 | -1.1410745E-02 | 0 | 0 |
| 5 | -34.0416 | 3.6316436E-01 | -3.629845E-01 | 1.9452745E+00 | -3.9413576E+00 | 3.9889209E+00 | 0 | 0 |
| 7 | -5.05045 | 1.050758E-01 | 3.1982228E-01 | -1.571298E+00 | 7.0877033E+00 | -1.4085698E+01 | 1.0440707E+01 | 0 |
| 8 | 5 | -5.8353401E-01 | 1.4999205E+00 | -2.953338E+00 | 3.8907612E+00 | -3.008719E+00 | 1.083017E+00 | 0 |
| 10 | -24.6538 | -2.2914054E-01 | 5.2994486E-01 | -7.0883458E-01 | 6.1265471E-01 | -2.9743805E-01 | 6.7519218E-02 | 0 |
| 11 | -5.61913 | -4.2360922E-02 | -1.6032408E-01 | -3.1737756E-01 | 1.256752E+00 | -1.5628421E+00 | 8.9763004E-01 | -1.9369902E-01 |
| 12 | -0.795714 | 1.0743369E+00 | -2.0667231E+00 | 2.4216063E+00 | -1.4381449E+00 | -7.6921067E-02 | 5.5120803E-01 | -1.9024389E-01 |
| 13 | 0.219165 | 4.1719638E-01 | -6.078324E-01 | 6.8077418E-01 | -5.1030247E-01 | 2.3372337E-01 | -5.8080774E-02 | 6.2253405E-03 |
| 14 | -1.0694 | -2.5264623E-01 | 1.8931389E-01 | -1.3231218E-01 | 6.4263368E-02 | -2.0609108E-02 | 3.7830314E-03 | -2.8915237E-04 |
| 15 | -77.4598 | 3.5311336E-02 | -2.9160004E-02 | 8.1941144E-03 | -1.0908332E-03 | 4.8790996E-05 | 8.4135287E-07 | -1.3879407E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.83 | mm | 0.00732 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.34 | mm | 0.0187 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.76 | mm | 0.0461 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.64 | mm | 0.0771 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.95 | mm | 0.0156 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.53 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
