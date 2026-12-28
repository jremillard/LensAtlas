# Miniature camera lens, 5 elements, 3.936 mm, f/2.2

- lens: US9575289B2/example-3
- source: US9575289B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.936
- f_number: 2.2
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.936 mm at
f/2.2, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5988 | 0.732 | 1.544 / 55.9 | element 1, asphere |
| 2 | -15.7333 | -0.019 | air | asphere |
| 3 | infinity | 0.072 | air | stop |
| 4 | -11.9013 | 0.153 | 1.634 / 23.8 | element 2, asphere |
| 5 | 4.87313 | 0.728 | air | asphere |
| 6 | 29.71108 | 0.267 | 1.634 / 23.8 | element 3, asphere |
| 7 | 15.56135 | 0.386 | air | asphere |
| 8 | -4.01211 | 0.777 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.01578 | 0.242 | air | asphere |
| 10 | -4.15704 | 0.639 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.40391 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.206 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.381617 | 1.4122919E-01 | -7.4477192E-02 | 5.4590515E-02 | -2.7885171E-02 | 2.4476074E-03 | -5.0061287E-03 |
| 2 | -441.5828 | -1.712768E-02 | 1.4123872E-02 | -4.9259127E-02 | 7.1883772E-02 | -6.815181E-02 | 1.9602446E-02 |
| 4 | -201.2693 | 1.3169831E-02 | 2.1940212E-02 | 7.4104433E-02 | -1.6774731E-01 | 1.6544316E-01 | -5.6931889E-02 |
| 5 | 12.06836 | 3.8616711E-02 | 8.9732439E-03 | 5.7626947E-02 | -7.2966385E-02 | 6.6088361E-02 | 1.2061432E-03 |
| 6 | 428.7046 | -1.6154707E-01 | -7.6917399E-02 | 6.7839125E-02 | -7.5061236E-02 | 3.62788E-02 | 0 |
| 7 | -102.099 | -1.1669692E-01 | -5.2720979E-02 | 3.0356933E-02 | -1.0407101E-02 | 6.7949244E-03 | 0 |
| 8 | 6.650593 | -6.9529536E-04 | 1.3388608E-02 | -5.853282E-02 | 5.1908415E-02 | -1.9657374E-02 | 3.0054623E-03 |
| 9 | -3.823424 | -8.8310794E-02 | 5.9413377E-02 | -3.4655529E-02 | 1.2030685E-02 | -1.8006271E-03 | 6.6474101E-05 |
| 10 | -50.38361 | -2.8008427E-02 | -2.4369591E-03 | 3.5533289E-03 | -3.2022476E-04 | -4.4595324E-05 | 4.8603428E-06 |
| 11 | -8.459879 | -2.7658921E-02 | 7.8991709E-03 | -2.1312039E-03 | 3.3069609E-04 | -2.4156713E-05 | 5.5636876E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.936 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.803 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
