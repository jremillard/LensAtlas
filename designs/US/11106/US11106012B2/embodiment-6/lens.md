# Wide-angle lens, 6 elements, 2.28 mm, f/2.52

- lens: US11106012B2/embodiment-6
- source: US11106012B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.28
- f_number: 2.52
- half_field_deg: 60.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
2.28 mm at f/2.52, with a half field of 60.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.55 | 0.832 | 1.6 / 60 | element 1, asphere |
| 2 | 19.45 | 0.366 | air | asphere |
| 3 | 2.465 | 0.35 | 1.7 / 15.5 | element 2, asphere |
| 4 | 2.121 | 0.317 | air | asphere |
| 5 | infinity | -0.043 | air | stop |
| 6 | 2.624 | 0.806 | 1.6 / 60 | element 3, asphere |
| 7 | -1.32 | -0.079 | air | asphere |
| 8 | infinity | 0.242 | air |  |
| 9 | 4.745 | 0.25 | 1.656 / 22.2 | element 4, asphere |
| 10 | 2.21 | 0.592 | air | asphere |
| 11 | -2.139 | 0.686 | 1.6 / 60 | element 5, asphere |
| 12 | -1.01 | 0.099 | air | asphere |
| 13 | 2.209 | 0.34 | 1.612 / 42.6 | element 6, asphere |
| 14 | 0.759 | 0.4 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.314 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7474 | 1.524E-01 | -9.0978E-02 | 5.0513E-02 | -1.9346E-02 | 4.6831E-03 | -6.118E-04 | 3.068E-05 |
| 2 | -5.4214 | 2.6852E-01 | -1.6184E-02 | -5.1073E-01 | 1.6336E+00 | -2.262E+00 | 1.5964E+00 | -4.1634E-01 |
| 3 | -3.7209 | 7.0961E-03 | -2.6836E-01 | 7.4342E-01 | -1.2341E+00 | 1.8636E+00 | -1.9939E+00 | 9.2563E-01 |
| 4 | -18.275 | 1.9951E-01 | -1.03E+00 | 7.0065E+00 | -3.091E+01 | 8.9576E+01 | -1.4478E+02 | 9.9733E+01 |
| 6 | 11.649 | -1.3269E-01 | 3.1114E-01 | -5.0814E+00 | 3.1114E+01 | -1.153E+02 | 2.2255E+02 | -1.7955E+02 |
| 7 | 0.33861 | -1.626E-01 | 3.3635E-01 | -1.3006E-01 | -2.5214E+00 | 7.5075E+00 | -9.8742E+00 | 4.845E+00 |
| 9 | -17.222 | -4.8592E-01 | 7.1379E-01 | -1.38E+00 | 2.2351E+00 | -3.2577E+00 | 2.4785E+00 | -9.1583E-01 |
| 10 | -0.56112 | -3.0662E-01 | 3.3621E-01 | -2.2873E-01 | 1.2704E-01 | -1.3184E-01 | 1.0785E-01 | -3.211E-02 |
| 11 | 1.0308 | 1.8684E-01 | -3.5907E-01 | 4.9478E-01 | -5.0815E-01 | 3.521E-01 | -1.2886E-01 | 1.875E-02 |
| 12 | -1.5441 | 3.2431E-01 | -5.092E-01 | 4.7195E-01 | -2.5713E-01 | 8.376E-02 | -1.5209E-02 | 1.1876E-03 |
| 13 | -73.727 | -2.0677E-01 | -4.0899E-02 | 1.0516E-01 | -4.6957E-02 | 9.9533E-03 | -1.059E-03 | 4.5519E-05 |
| 14 | -6.8451 | -1.73E-01 | 9.6918E-02 | -4.1949E-02 | 1.2157E-02 | -2.306E-03 | 2.568E-04 | -1.2351E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.28 | mm | 0.00912 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.07 | mm | 0.0486 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -37.22 | mm | 0.298 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.59 | mm | 0.0127 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.56 | mm | 0.0525 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
