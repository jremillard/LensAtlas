# Miniature camera lens, 5 elements, 5.45 mm, f/2.82

- lens: US9581789B2/embodiment-10
- source: US9581789B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.45
- f_number: 2.82
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.45 mm at f/2.82, with a half field of 22.5 degrees.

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
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.451 | 0.862 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.892 | -0.016 | air | asphere |
| 3 | infinity | 0.066 | air | stop |
| 4 | -11.463 | 0.3 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.606 | 0.403 | air | asphere |
| 6 | 14.458 | 0.455 | 1.639 / 23.5 | element 3, asphere |
| 7 | -14.275 | 0 | air | asphere |
| 8 | infinity | 0.171 | air |  |
| 9 | -8.933 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 10 | 15.979 | 0.997 | air | asphere |
| 11 | -5.533 | 0.4 | 1.535 / 55.7 | element 5, asphere |
| 12 | 5.79 | 0.3 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.487 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.105 | 2.4272E-01 | -2.5071E-01 | 2.4592E-01 | -1.9648E-01 | 9.0929E-02 | -2.8597E-02 |
| 2 | 9.6382 | -1.047E-01 | 1.2093E-01 | -3.7416E-02 | -8.0927E-02 | 5.3253E-02 | -7.7552E-03 |
| 4 | 74.988 | -3.0103E-02 | 1.5793E-01 | 6.1529E-01 | -2.5474E+00 | 3.5335E+00 | -1.7448E+00 |
| 5 | 4.2624 | 1.1592E-01 | 6.2025E-02 | 1.2814E+00 | -5.0702E+00 | 9.2247E+00 | -6.2975E+00 |
| 6 | -9.6336 | -9.3674E-02 | 3.445E-01 | -3.5136E-01 | 7.4918E-01 | -5.2668E-01 | 0 |
| 7 | 27.452 | -4.0353E-01 | 1.4771E+00 | -3.5615E+00 | 4.9269E+00 | -2.4719E+00 | 0 |
| 9 | -3.3305 | -2.0991E-01 | 1.1906E+00 | -2.7711E+00 | 1.7196E+00 | 1.67E+00 | -1.8097E+00 |
| 10 | -5.2779 | 2.1711E-01 | 1.7701E-01 | -9.5283E-01 | 1.1913E+00 | -6.7123E-01 | 1.4481E-01 |
| 11 | -89.331 | -6.1319E-02 | 8.6926E-02 | -4.3518E-02 | 9.6963E-03 | -6.1726E-04 | -4.9237E-05 |
| 12 | -75.487 | -2.5083E-02 | -8.4826E-03 | 1.6544E-02 | -8.764E-03 | 1.9603E-03 | -1.6121E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.45 | mm | 0.0218 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.31 | mm | 0.0905 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.48 | mm | 0.0838 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.22 | mm | 0.0418 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
