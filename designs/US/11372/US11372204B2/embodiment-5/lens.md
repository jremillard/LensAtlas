# Miniature camera lens, 6 elements, 6.49 mm, f/2.48

- lens: US11372204B2/embodiment-5
- source: US11372204B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.49
- f_number: 2.48
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.49 mm at f/2.48, with a half field of 22.2 degrees.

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
- Half field: 22.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.678 | air | stop |
| 2 | 1.53 | 1.01 | 1.545 / 56.1 | element 1, asphere |
| 3 | -34.483 | 0.037 | air | asphere |
| 4 | -5.726 | 0.22 | 1.671 / 19.5 | element 2, asphere |
| 5 | 23.056 | 0.243 | air | asphere |
| 6 | infinity | 0.12 | air |  |
| 7 | 41.918 | 0.288 | 1.614 / 26 | element 3, asphere |
| 8 | 5.672 | 0.443 | air | asphere |
| 9 | 26.298 | 0.242 | 1.671 / 19.5 | element 4, asphere |
| 10 | -54.712 | 0.038 | air | asphere |
| 11 | -4.582 | 0.22 | 1.544 / 56 | element 5, asphere |
| 12 | -23.965 | 0.062 | air | asphere |
| 13 | infinity | 1.292 | air |  |
| 14 | -3.065 | 0.689 | 1.534 / 55.9 | element 6, asphere |
| 15 | -15.796 | 0.2 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.377 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.28688 | 3.3299E-03 | 8.6044E-03 | -5.9891E-03 | 3.1111E-03 | -1.1177E-03 | 0 | 0 |
| 3 | 90 | 4.7693E-02 | 1.3114E-03 | -4.4109E-02 | 3.3761E-02 | -8.649E-03 | 0 | 0 |
| 4 | -82.273 | 1.2079E-01 | -2.8014E-02 | 4.5799E-03 | 1.6991E-02 | -1.169E-02 | 0 | 0 |
| 5 | -88.135 | 1.8393E-01 | -1.2356E-01 | 4.8212E-01 | -8.4396E-01 | 9.3727E-01 | -3.993E-01 | 0 |
| 7 | 90 | 2.4101E-03 | 2.9633E-02 | 2.5267E-01 | -3.6356E-01 | 2.9633E-01 | -9.3552E-02 | 0 |
| 8 | 25.306 | -8.1633E-02 | 4.2138E-02 | 1.523E-01 | -3.0596E-01 | 2.5854E-01 | -8.1737E-02 | 0 |
| 9 | -15.64 | -3.2735E-01 | 8.7255E-01 | -5.1441E+00 | 1.4782E+01 | -2.3137E+01 | 1.8021E+01 | -5.3931E+00 |
| 10 | -70.095 | -6.4765E-01 | 1.8916E+00 | -4.7064E+00 | 7.6945E+00 | -8.7239E+00 | 5.795E+00 | -1.5556E+00 |
| 11 | -5.8012 | -5.1951E-01 | 1.991E+00 | -3.0119E+00 | 7.6936E-01 | 2.1464E+00 | -1.9759E+00 | 5.0968E-01 |
| 12 | -90 | 1.7287E-02 | 4.1976E-01 | -1.0349E+00 | 1.1361E+00 | -6.7823E-01 | 2.1448E-01 | -2.8385E-02 |
| 14 | -11.936 | -1.0601E-01 | 9.8051E-02 | -4.9694E-02 | 1.4744E-02 | -2.0737E-03 | -9.9228E-06 | 3.7273E-05 |
| 15 | -90 | -1.3196E-01 | 9.364E-02 | -4.829E-02 | 1.7231E-02 | -4.2681E-03 | 6.8777E-04 | -6.2934E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 14 | -3.0929E-06 |
| 15 | 2.4336E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.49 | mm | 0.026 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.72 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.82 | mm | 0.0546 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.72 | mm | 0.0858 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 26.51 | mm | 0.212 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.45 | mm | 0.0836 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.26 | mm | 0.0581 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
