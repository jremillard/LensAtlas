# Wide-angle lens, 6 elements, 1.85 mm, f/2.5

- lens: US11106012B2/embodiment-7
- source: US11106012B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2.5
- half_field_deg: 66.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
1.85 mm at f/2.5, with a half field of 66.5 degrees.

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
- Half field: 66.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.698 | 0.775 | 1.6 / 60 | element 1, asphere |
| 2 | -44.022 | 0.439 | air | asphere |
| 3 | -100 | 0.571 | 1.669 / 19.5 | element 2, asphere |
| 4 | 24.132 | 0.144 | air | asphere |
| 5 | infinity | -0.011 | air | stop |
| 6 | 4.79 | 0.636 | 1.6 / 60 | element 3, asphere |
| 7 | -1.231 | -0.043 | air | asphere |
| 8 | infinity | 0.276 | air |  |
| 9 | 4.028 | 0.25 | 1.66 / 20.4 | element 4, asphere |
| 10 | 2.106 | 0.564 | air | asphere |
| 11 | -1.94 | 0.752 | 1.6 / 60 | element 5, asphere |
| 12 | -0.773 | 0.03 | air | asphere |
| 13 | 1.421 | 0.34 | 1.639 / 23.5 | element 6, asphere |
| 14 | 0.596 | 0.4 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.629 | 1.6473E-01 | -8.6875E-02 | 4.4336E-02 | -1.5723E-02 | 3.6212E-03 | -4.7731E-04 | 2.7179E-05 |
| 2 | 48.665 | 2.5351E-01 | 3.4491E-02 | -4.5107E-01 | 1.0843E+00 | -1.1989E+00 | 6.9357E-01 | -1.5482E-01 |
| 3 | 90 | 4.0088E-02 | -2.3534E-01 | 7.1432E-01 | -1.5556E+00 | 2.007E+00 | -1.434E+00 | 4.3769E-01 |
| 4 | -89.537 | 9.5065E-02 | -1.3905E-01 | 2.5282E+00 | -1.6342E+01 | 6.2759E+01 | -1.244E+02 | 1.0855E+02 |
| 6 | 36.71 | -5.5707E-02 | 3.1603E-01 | -6.6878E+00 | 4.7447E+01 | -2.0063E+02 | 4.5891E+02 | -4.5267E+02 |
| 7 | 0.41924 | -3.3359E-02 | -2.9794E-01 | 2.3468E+00 | -1.0996E+01 | 2.5692E+01 | -3.0604E+01 | 1.3269E+01 |
| 9 | 7.308 | -2.8354E-01 | 8.2805E-02 | -4.6045E-01 | 1.7528E+00 | -4.1319E+00 | 4.5526E+00 | -2.0441E+00 |
| 10 | -0.45111 | -1.5688E-01 | -5.7491E-02 | 3.2648E-01 | -5.0409E-01 | 4.0319E-01 | -1.6642E-01 | 2.7277E-02 |
| 11 | 0.70597 | 1.9715E-01 | -2.4555E-01 | 2.5134E-01 | -1.2988E-01 | 4.6331E-02 | -1.3298E-02 | 2.2624E-03 |
| 12 | -1.4768 | 3.4259E-01 | -5.7747E-01 | 5.2437E-01 | -2.6835E-01 | 8.3898E-02 | -1.5164E-02 | 1.2037E-03 |
| 13 | -31.079 | -1.0191E-01 | -1.9951E-01 | 2.1412E-01 | -9.8697E-02 | 2.5144E-02 | -3.3977E-03 | 1.8886E-04 |
| 14 | -5.3774 | -1.5305E-01 | 6.9137E-02 | -2.0809E-02 | 2.6796E-03 | 1.7446E-04 | -9.5615E-05 | 8.0589E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.0074 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.78 | mm | 0.0542 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -29.01 | mm | 0.232 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.72 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.92 | mm | 0.0154 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
