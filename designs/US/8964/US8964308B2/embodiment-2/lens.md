# Miniature camera lens, 5 elements, 3.6 mm, f/2.3

- lens: US8964308B2/embodiment-2
- source: US8964308B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.3
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.6 mm at f/2.3, with a
half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.001 | air | stop |
| 2 | 4.543 | 0.838 | 1.544 / 55.9 | element 1, asphere |
| 3 | -1.742 | 0.151 | air | asphere |
| 4 | -45.662 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.885 | 0.588 | air | asphere |
| 6 | -5.769 | 0.392 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.48 | 0.284 | air | asphere |
| 8 | -0.872 | 0.28 | 1.65 / 21.4 | element 4, asphere |
| 9 | -1.102 | 0.088 | air | asphere |
| 10 | 1.461 | 0.946 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.105 | 0.6 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -16.869 | -5.6025E-02 | -4.7769E-02 | -4.1609E-02 | -5.1174E-02 | 1.448E-01 | -1.3863E-01 | 0 |
| 3 | -6.212 | -1.6437E-01 | 6.738E-02 | -5.2712E-02 | -1.4612E-02 | 3.1936E-02 | -1.6681E-02 | 0 |
| 4 | -70 | -1.0276E-01 | 1.1481E-01 | 2.3018E-02 | -8.9465E-02 | 6.9856E-02 | -1.953E-02 | 0 |
| 5 | -19.54 | -3.3913E-02 | -2.8809E-02 | 1.6042E-01 | -2.3609E-01 | 1.7294E-01 | -4.9026E-02 | 0 |
| 6 | -6.1519 | -7.2158E-02 | -4.4879E-02 | -2.0486E-02 | -9.0022E-03 | 8.5886E-03 | 6.4189E-02 | -3.6022E-02 |
| 7 | 1.6386 | -3.2871E-02 | -4.2346E-02 | 1.5883E-02 | 2.8732E-02 | -4.2298E-03 | -1.0742E-03 | -1.365E-03 |
| 8 | -4.6571 | -8.2801E-02 | -3.2898E-02 | 1.1844E-01 | -4.5878E-02 | -5.5154E-03 | 2.8356E-03 | -9.9861E-05 |
| 9 | -0.66918 | 1.4368E-01 | -5.0438E-02 | 1.6954E-02 | 9.2086E-03 | -2.6803E-03 | -2.2884E-03 | 8.6101E-04 |
| 10 | -12.892 | -1.0867E-01 | 5.7136E-02 | -4.2967E-02 | 2.1405E-02 | -5.7943E-03 | 8.2591E-04 | -4.9856E-05 |
| 11 | -5.0252 | -5.1756E-02 | 2.2054E-02 | -8.9108E-03 | 2.3408E-03 | -3.7739E-04 | 3.341E-05 | -1.2457E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.17 | mm | 0.0334 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.67 | mm | 0.0614 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.26 | mm | 0.0981 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -112.84 | mm | 0.903 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -114.795): element is nearly afocal; the printed
  rounded radii give -114.8, within their rounding of -112.84.
