# Miniature camera lens, 6 elements, 3.24 mm, f/2.25

- lens: US9354426B2/embodiment-5
- source: US9354426B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.24
- f_number: 2.25
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.24 mm at f/2.25, with a half field of
40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.112 | air | stop |
| 2 | 2.233 | 0.387 | 1.535 / 56.3 | element 1, asphere |
| 3 | 7.446 | 0.06 | air | asphere |
| 4 | 2.651 | 0.256 | 1.633 / 23.4 | element 2, asphere |
| 5 | 2.835 | 0.224 | air | asphere |
| 6 | -28.571 | 0.686 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.108 | 0.18 | air | asphere |
| 8 | -0.823 | 0.345 | 1.633 / 23.4 | element 4, asphere |
| 9 | -1.57 | 0.053 | air | asphere |
| 10 | 6.091 | 0.921 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.859 | 0.067 | air | asphere |
| 12 | 6.823 | 0.387 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.71 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.444 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -2.2134 | 4.2222E-03 | 4.3401E-01 | -1.5917E+00 | 1.706E+00 | 2.0282E+00 | -3.6199E+00 |
| 3 | -16.024 | -1.9156E-01 | 1.9053E-01 | 6.5246E-01 | -1.5698E+00 | 6.6955E-01 | -3.4243E-01 |
| 4 | -20 | -2.9127E-01 | 5.7747E-01 | -1.0863E+00 | 1.1754E+00 | 1.4439E-02 | -1.9141E+00 |
| 5 | -2.8509 | -2.7784E-01 | 2.2287E-01 | -1.9672E-01 | 1.0448E-01 | -2.7001E-01 | 1.111E-01 |
| 6 | -1 | -1.3537E-01 | -3.855E-02 | 1.2037E-01 | -1.5649E-01 | -1.1287E-01 | 1.2615E-01 |
| 7 | 0.46261 | -4.59E-02 | -1.6872E-01 | 5.7257E-02 | 1.5621E-02 | -2.1144E-03 | -7.7322E-03 |
| 8 | -1.3111 | 3.2307E-01 | -8.9506E-01 | 1.132E+00 | -9.2436E-01 | 5.9454E-01 | -1.9054E-01 |
| 9 | -1.9309 | 1.3518E-01 | -2.7409E-01 | 3.245E-01 | -2.4822E-01 | 1.289E-01 | -2.8163E-02 |
| 10 | -19.773 | -1.7326E-01 | 1.4917E-01 | -9.7622E-02 | 1.4582E-02 | 2.3164E-03 | 7.8494E-04 |
| 11 | -4.7709 | -5.8048E-02 | -3.4956E-02 | 1.041E-01 | -8.3531E-02 | 2.6542E-02 | -2.7389E-03 |
| 12 | -1 | -1.3872E-01 | 3.9401E-02 | -7.2971E-03 | 6.5865E-04 | 1.722E-04 | -3.1458E-05 |
| 13 | -4.6524 | -7.5707E-02 | 2.4043E-02 | -6.1049E-03 | 1.0253E-03 | -1.0923E-04 | 5.5298E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.24 | mm | 0.013 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 42 | mm | 0.336 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.22 | mm | 0.0338 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.33 | mm | 0.0266 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.48 | mm | 0.0118 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.52 | mm | 0.0122 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
