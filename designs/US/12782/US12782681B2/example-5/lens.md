# Wide-angle lens, 7 elements, 2.245 mm, f/2.5

- lens: US12782681B2/example-5
- source: US12782681B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.245
- f_number: 2.5
- half_field_deg: 55.78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 7 elements and 14 aspheric surfaces. The focal length is 2.245 mm at
f/2.5, with a half field of 55.78 degrees.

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
- Half field: 55.78 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.458 | 0.4 | 1.53504 / 55.7 | element 1, asphere |
| 2 | 2.118 | 0.58 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -3.465 | 0.49 | 1.53504 / 55.7 | element 2, asphere |
| 5 | -1.376 | 0.05 | air | asphere |
| 6 | 8.119 | 0.89 | 1.53504 / 55.7 | element 3, asphere |
| 7 | -2.162 | 0.08 | air | asphere |
| 8 | -1.407 | 0.34 | 1.6707 / 19.3 | element 4, asphere |
| 9 | -2.759 | 0.1 | air | asphere |
| 10 | 19.587 | 0.78 | 1.53504 / 55.7 | element 5, asphere |
| 11 | -7.259 | 0.1 | air | asphere |
| 12 | -10.932 | 0.4 | 1.53504 / 55.7 | element 6, asphere |
| 13 | -2.257 | 0.1 | air | asphere |
| 14 | 1.51 | 0.5 | 1.6707 / 19.3 | element 7, asphere |
| 15 | 0.936 | 0.63 | air | asphere |
| 16 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 17 | infinity | 0.13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10 | 2.47895E-01 | -2.07611E-01 | 1.92539E-01 | -1.07413E-01 | 2.80386E-02 | 3.03216E-03 | -2.57441E-03 |
| 2 | 3.7758 | 3.44844E-01 | -4.37041E-03 | -1.26955E+00 | 6.22456E+00 | -1.38639E+01 | 1.65132E+01 | -8.028E+00 |
| 4 | 0 | -1.23183E-01 | -3.84616E-01 | 1.29881E+00 | -2.78564E+00 | 0 | 0 | 0 |
| 5 | 0 | -1.05101E-01 | 1.27912E-01 | -8.19392E-01 | 1.79775E+00 | -1.83464E+00 | 0 | 0 |
| 6 | 0 | -4.5855E-02 | 3.17041E-02 | 9.22088E-03 | -3.28449E-02 | -3.76701E-03 | 0 | 0 |
| 7 | 0 | -1.35054E-01 | 1.59987E-01 | -9.10422E-02 | 1.05087E-02 | 0 | 0 | 0 |
| 8 | 0 | 1.63585E-01 | 9.60355E-02 | -8.29861E-02 | 2.45568E-04 | 1.31236E-02 | 0 | 0 |
| 9 | 0 | 1.00876E-01 | 3.6042E-02 | -3.91878E-02 | 9.9113E-03 | -5.81637E-04 | 0 | 0 |
| 10 | 0 | -9.01749E-02 | 6.85541E-02 | -1.39937E-02 | 4.66725E-04 | 0 | 0 | 0 |
| 11 | 0 | -1.92859E-01 | 1.0818E-01 | -1.78849E-02 | 1.04349E-03 | 0 | 0 | 0 |
| 12 | 0 | -5.90942E-02 | 3.09392E-02 | -8.946E-03 | 1.30745E-03 | 0 | 0 | 0 |
| 13 | 0 | 1.61211E-01 | -5.92086E-02 | 1.20593E-02 | -9.47694E-04 | 0 | 0 | 0 |
| 14 | -0.512936 | -2.13959E-01 | 5.36712E-02 | -1.02618E-02 | 3.48894E-04 | 0 | 0 | 0 |
| 15 | -2.98502 | -9.15929E-02 | 3.21065E-02 | -7.4885E-03 | 1.05863E-03 | -8.69042E-05 | 3.07161E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.245 | mm | 0.00898 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.085 | mm | 0.0487 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.939 | mm | 0.0315 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.29 | mm | 0.0263 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.764 | mm | 0.0381 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 10 | mm | 0.08 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.09 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 55.78 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 2.94441): the printed height is that without distortion.
