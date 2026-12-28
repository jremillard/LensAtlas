# Miniature camera lens, 4 elements, 4.891 mm, f/2.8

- lens: US8605195B2/example-2
- source: US8605195B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.891
- f_number: 2.8
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Opto, Inc. from the patent "Image-taking lens system,
image-taking device provided with an image-taking lens system, and portable terminal provided with
an image-taking device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.891 mm at
f/2.8, with a half field of 35.7 degrees.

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
- Half field: 35.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.954 | 0.66 | 1.5447 / 56.2 | element 1, asphere |
| 2 | -11.137 | -0.014 | air | asphere |
| 3 | infinity | 0.145 | air | stop |
| 4 | -17.768 | 0.495 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.31 | 0.893 | air | asphere |
| 6 | -4.507 | 1.253 | 1.5447 / 56.2 | element 3, asphere |
| 7 | -1.325 | 0.454 | air | asphere |
| 8 | -5.629 | 0.5 | 1.5447 / 56.2 | element 4, asphere |
| 9 | 1.87 | 0.669 | air | asphere |
| 10 | infinity | 0.145 | 1.5163 / 64.1 |  |
| 11 | infinity | 0.522424 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.41447 | 8.2113E-04 | -1.7183E-02 | 1.7099E-02 | -1.5795E-02 | 0 | 0 |
| 2 | -16.345 | 3.1074E-02 | -2.9083E-02 | -1.2385E-02 | 5.1158E-03 | 0 | 0 |
| 4 | 50 | 9.3526E-02 | -5.0897E-02 | -1.9591E-04 | 2.5374E-02 | -1.3008E-02 | 0 |
| 5 | -1.0094 | 8.4431E-02 | 2.3185E-04 | -3.3866E-02 | 4.8761E-02 | -1.7606E-02 | 0 |
| 6 | -17.117 | -4.0153E-02 | -2.4438E-02 | 2.8161E-02 | -1.5547E-02 | 3.7649E-03 | 0 |
| 7 | -4.3889 | -1.0654E-01 | 5.3838E-02 | -2.7179E-02 | 8.5696E-03 | -9.6812E-04 | 0 |
| 8 | -39.177 | -9.4171E-02 | 2.5603E-02 | -9.4067E-04 | -4.8672E-04 | 7.2963E-05 | -3.2021E-06 |
| 9 | -10.009 | -4.7981E-02 | 1.1779E-02 | -2.0554E-03 | 2.1393E-04 | -1.1453E-05 | 2.3577E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.891 | mm | 0.0196 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.7 deg | 3.528 | mm | 0.0706 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
