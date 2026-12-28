# Wide-angle lens, 5 elements, 2.24 mm, f/2.4

- lens: US9235031B2/embodiment-8
- source: US9235031B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 2.4
- half_field_deg: 51.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Glory Science Co., Ltd. from the patent "Wide-angle image taking lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.24 mm at f/2.4, with a half field
of 51.9 degrees.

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
- Half field: 51.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8377 | 0.23 | 1.515 / 57 | element 1, asphere |
| 2 | 1.345 | 0.34 | air | asphere |
| 3 | infinity | 0.04 | air | stop |
| 4 | 4.6538 | 0.62 | 1.515 / 57 | element 2, asphere |
| 5 | -3.368 | 0.13 | air | asphere |
| 6 | 7.9251 | 0.23 | 1.632 / 23 | element 3, asphere |
| 7 | 2.7445 | 0.14 | air | asphere |
| 8 | 15 | 1.2 | 1.544 / 56.5 | element 4, asphere |
| 9 | -0.7035 | 0.03 | air | asphere |
| 10 | 1.6046 | 0.43 | 1.632 / 23 | element 5, asphere |
| 11 | 0.5689 | 0.41 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.1172 | 4.1427E-01 | -2.0107E-01 | 1.3946E+00 | -2.7129E+00 | 3.1701E+00 | -3.6504E-02 |
| 2 | 2.3128 | 4.2619E-01 | 5.068E-01 | -2.2617E+00 | 1.0093E+01 | -2.5367E-01 | 3.9616E-04 |
| 4 | 4.1555 | -3.319E-02 | -1.0939E-01 | -1.9448E-01 | -1.9872E-03 | 1.7669E-01 | -5.1647E-02 |
| 5 | 12.567 | -3.5839E-01 | -2.1591E-01 | -9.481E-02 | 2.7002E-01 | -3.6239E-01 | -2.4597E-02 |
| 6 | -30 | -5.9729E-01 | 1.033E-01 | -1.4988E-01 | -3.07E-02 | 4.1266E-01 | -2.589E-02 |
| 7 | -30 | -2.3819E-01 | 1.1489E-01 | 3.3383E-02 | -7.6904E-02 | 1.2892E-02 | 1.0414E-02 |
| 8 | 30 | 3.7204E-02 | -6.3315E-02 | 1.0018E-01 | -1.0751E-01 | 6.1117E-02 | -1.4889E-02 |
| 9 | -3.6774 | -2.1441E-01 | 1.7598E-01 | -9.8957E-02 | 2.7301E-02 | 6.3911E-03 | -2.8758E-03 |
| 10 | -5.4529 | -2.0443E-01 | 6.8815E-02 | -3.2376E-02 | 2.7952E-03 | 1.2383E-04 | -2.6701E-05 |
| 11 | -3.8215 | -1.2284E-01 | 4.6913E-02 | -1.5818E-02 | 3.04E-03 | -2.9077E-04 | 8.5589E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.00896 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.59 | mm | 0.0927 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.9 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.76 | mm | 0.0541 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
