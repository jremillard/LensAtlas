# Wide-angle lens, 5 elements, 2.95 mm, f/2.05

- lens: US11668898B2/embodiment-10
- source: US11668898B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.95
- f_number: 2.05
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 2.95 mm at f/2.05, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.152 | air |  |
| 2 | 1.54 | 0.329 | 1.544 / 56 | element 1, asphere |
| 3 | 4.229 | 0.049 | air | asphere |
| 4 | infinity | 0.393 | air | stop |
| 5 | -17.944 | 0.37 | 1.544 / 56 | element 2, asphere |
| 6 | -6.728 | -0.192 | air | asphere |
| 7 | infinity | 0.237 | air |  |
| 8 | 98.701 | 0.394 | 1.686 / 18.4 | element 3, asphere |
| 9 | 2.53 | 0.16 | air | asphere |
| 10 | 3.162 | 0.918 | 1.529 / 45.4 | element 4, asphere |
| 11 | -0.67 | 0.12 | air | asphere |
| 12 | -9.881 | 0.337 | 1.53 / 55.8 | element 5, asphere |
| 13 | 0.654 | 0.7 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.264 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.598 | 8.1846E-02 | 7.1405E-02 | -4.4623E-01 | 9.0034E-01 | -9.2495E-01 | 0 | 0 |
| 3 | -34.96 | 4.4827E-02 | -1.1634E-01 | -2.9821E-02 | -2.5757E-02 | -3.4279E-01 | 0 | 0 |
| 5 | 0 | -1.0586E-01 | 4.1051E-01 | -4.0869E+00 | 1.2018E+01 | -1.8424E+01 | 9.0924E+00 | 0 |
| 6 | -22.123 | -8.1995E-01 | 4.1324E+00 | -1.3462E+01 | 2.0328E+01 | -1.5637E+01 | 5.0399E+00 | 0 |
| 8 | 90 | -1.0644E+00 | 3.9485E+00 | -9.4425E+00 | 9.1059E+00 | -1.4754E+00 | -1.4002E+00 | 0 |
| 9 | -1 | -7.4242E-01 | 1.4147E+00 | -1.9946E+00 | 1.5725E+00 | -6.5126E-01 | 1.2262E-01 | 0 |
| 10 | -87.008 | -5.8699E-02 | -4.6023E-01 | 1.2502E+00 | -1.5863E+00 | 1.0539E+00 | -3.4933E-01 | 4.5784E-02 |
| 11 | -4.0528 | -1.3546E-01 | -6.5591E-02 | 1.3555E-01 | -3.1827E-02 | -4.5697E-03 | 8.0151E-04 | 2.3706E-04 |
| 12 | 0 | -8.7165E-02 | -5.9621E-01 | 1.2325E+00 | -1.2087E+00 | 7.0027E-01 | -2.4839E-01 | 5.2929E-02 |
| 13 | -4.9463 | -1.9159E-01 | 1.4298E-01 | -7.1729E-02 | 2.3892E-02 | -5.4095E-03 | 8.257E-04 | -8.108E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | -6.2292E-03 | 3.1163E-04 |
| 13 | 4.564E-06 | -1.0915E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.95 | mm | 0.0118 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.27 | mm | 0.0342 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.56 | mm | 0.156 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.79 | mm | 0.0303 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.14 | mm | 0.00912 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.15 | mm | 0.0092 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
