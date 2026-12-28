# Miniature camera lens, 6 elements, 2.98 mm, f/2.5

- lens: US9354426B2/embodiment-8
- source: US9354426B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.5
- half_field_deg: 39.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION., LTD. from the patent "Optical image lens system". It
has 6 elements and 12 aspheric surfaces. The focal length is 2.98 mm at f/2.5, with a half field of
39.6 degrees.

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
- Half field: 39.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.069 | air | stop |
| 2 | 1.995 | 0.314 | 1.535 / 56.3 | element 1, asphere |
| 3 | 2.111 | 0.086 | air | asphere |
| 4 | 1.545 | 0.291 | 1.535 / 56.3 | element 2, asphere |
| 5 | 2.367 | 0.187 | air | asphere |
| 6 | 4.412 | 0.53 | 1.535 / 56.3 | element 3, asphere |
| 7 | -3.565 | 0.254 | air | asphere |
| 8 | -0.749 | 0.339 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.44 | 0.035 | air | asphere |
| 10 | 2.419 | 0.944 | 1.535 / 56.3 | element 5, asphere |
| 11 | -0.851 | 0.117 | air | asphere |
| 12 | infinity | 0.288 | 1.535 / 56.3 | element 6, asphere |
| 13 | 0.692 | 0.6 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -3.3872 | -1.908E-02 | 2.804E-01 | -9.4735E-01 | 6.6878E-01 | 2.0138E+00 | -3.6224E+00 |
| 3 | -20 | -1.402E-01 | 1.2134E-01 | -7.1546E-02 | -1.3245E+00 | 9.3684E-01 | -3.4626E-01 |
| 4 | -7.0403 | -2.7603E-01 | 4.7847E-01 | -1.215E+00 | 8.9715E-01 | -1.1319E-01 | -1.9154E+00 |
| 5 | -2.8509 | -2.851E-01 | 1.9989E-01 | -2.4674E-01 | 1.4256E-01 | -2.6736E-01 | 1.5059E-01 |
| 6 | -20 | -1.7987E-01 | -8.8145E-02 | 1.0272E-01 | -1.0705E-01 | -9.8516E-02 | 1.587E-01 |
| 7 | 5.4921 | -5.6842E-02 | -1.8252E-01 | 5.3588E-02 | 1.2928E-02 | 3.9173E-03 | 2.2232E-03 |
| 8 | -1.8084 | 3.5026E-01 | -8.8762E-01 | 1.1341E+00 | -9.2008E-01 | 5.8851E-01 | -1.9669E-01 |
| 9 | -2.4885 | 1.4882E-01 | -2.7313E-01 | 3.2233E-01 | -2.494E-01 | 1.2865E-01 | -2.9165E-02 |
| 10 | -5.0536 | -1.693E-01 | 1.6262E-01 | -9.3225E-02 | 1.4915E-02 | 9.5168E-04 | 2.014E-04 |
| 11 | -6.2338 | -2.2263E-02 | -2.9637E-02 | 1.0177E-01 | -8.4146E-02 | 2.6664E-02 | -2.7546E-03 |
| 12 | -1 | -1.3658E-01 | 3.7702E-02 | -6.7813E-03 | -1.1484E-03 | 6.1364E-04 | 8.7446E-06 |
| 13 | -5.6909 | -7.3282E-02 | 2.1195E-02 | -5.9747E-03 | 1.0568E-03 | -9.2687E-05 | 1.9503E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 34.97 | mm | 0.28 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 7.41 | mm | 0.0593 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.78 | mm | 0.0302 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.98 | mm | 0.0238 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.29 | mm | 0.0103 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
