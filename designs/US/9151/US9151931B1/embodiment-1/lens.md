# Miniature camera lens, 5 elements, 4.01 mm, f/2.45

- lens: US9151931B1/embodiment-1
- source: US9151931B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 2.45
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly, image capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.01 mm at f/2.45, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.264 | air | stop |
| 2 | 1.455 | 0.456 | 1.542 / 62.9 | element 1, asphere |
| 3 | 17.54 | 0.144 | air | asphere |
| 4 | 16.858 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 3.103 | 0.437 | air | asphere |
| 6 | -3.925 | 0.651 | 1.53 / 55.8 | element 3, asphere |
| 7 | -6.098 | 0.257 | air | asphere |
| 8 | 1.943 | 0.431 | 1.544 / 55.9 | element 4, asphere |
| 9 | 28.571 | 0.698 | air | asphere |
| 10 | -2.139 | 0.429 | 1.53 / 55.8 | element 5, asphere |
| 11 | 5.832 | 0.315 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.33148 | 7.1573E-04 | 9.769E-03 | -1.5301E-03 | 1.4098E-02 | -4.5389E-03 | 2.2113E-02 | 1.055E-02 |
| 3 | -1 | -2.5328E-03 | 2.4091E-02 | 1.2689E-02 | -1.9008E-02 | 2.9005E-02 | 3.7437E-02 | -3.9497E-02 |
| 4 | -1 | -5.0684E-02 | 9.5224E-02 | -2.6777E-02 | -8.6382E-02 | 3.5308E-02 | 2.1552E-01 | -2.8573E-01 |
| 5 | 0.2892 | -1.8355E-02 | 1.328E-01 | -5.6835E-02 | 1.0646E-02 | 1.1194E-01 | -6.1206E-02 | 2.342E-02 |
| 6 | 14.524 | -1.9831E-01 | 2.9167E-01 | -8.17E-01 | 5.6683E-01 | 1.1843E+00 | -2.6094E+00 | 1.5961E+00 |
| 7 | 17.358 | -4.7168E-01 | 6.4141E-01 | -1.3256E+00 | 1.9874E+00 | -1.8352E+00 | 9.0023E-01 | -1.7539E-01 |
| 8 | -8.6375 | -1.045E-01 | 7.5493E-02 | -1.8112E-01 | 1.7401E-01 | -9.8537E-02 | 3.1084E-02 | -4.2357E-03 |
| 9 | 35.643 | 9.9012E-02 | -7.1448E-02 | 5.3782E-03 | 1.3016E-02 | -6.1362E-03 | 1.1256E-03 | -7.6431E-05 |
| 10 | -0.2594 | -9.4343E-02 | 9.7734E-02 | -2.058E-02 | -1.2336E-03 | 1.1927E-03 | -1.8246E-04 | 9.4642E-06 |
| 11 | 3.3397 | -1.2954E-01 | 6.3156E-02 | -2.6919E-02 | 7.3548E-03 | -1.2959E-03 | 1.4433E-04 | -7.5662E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.89 | mm | 0.0471 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -23.19 | mm | 0.186 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
