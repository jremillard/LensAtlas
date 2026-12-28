# Miniature camera lens, 4 elements, 6.14 mm, f/2.85

- lens: US7920340B2/embodiment-4
- source: US7920340B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.14
- f_number: 2.85
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 4 elements and 8 aspheric surfaces. The focal length is 6.14 mm at f/2.85,
with a half field of 31.7 degrees.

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
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.324 | air | stop |
| 2 | 1.91107 | 0.899 | 1.544 / 55.9 | element 1, asphere |
| 3 | -29.4597 | 0.073 | air | asphere |
| 4 | -32.8263 | 0.365 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.0572 | 1.138 | air | asphere |
| 6 | -2.11102 | 1.354 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.51931 | 0.54 | air | asphere |
| 8 | 5.1224 | 0.523 | 1.53 / 55.8 | element 4, asphere |
| 9 | 1.86351 | 0.78 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1.032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0912349 | 3.36879E-03 | -6.02694E-05 | 2.12558E-03 | -2.50251E-03 | 0 | 0 | 0 |
| 3 | -10755.2 | -8.48082E-03 | -9.08945E-03 | 5.57279E-03 | -5.21655E-03 | 0 | 0 | 0 |
| 4 | -15929.6 | 7.84874E-03 | -1.24808E-02 | 8.58581E-03 | -3.0237E-03 | 0 | 0 | 0 |
| 5 | 4.10612 | 2.93045E-02 | 4.33748E-03 | -5.64936E-03 | 1.07016E-02 | 0 | 0 | 0 |
| 6 | -1.69217 | -5.14203E-02 | -1.61437E-02 | 2.83906E-04 | 7.72158E-04 | -8.85615E-04 | -2.13268E-04 | 6.08573E-05 |
| 7 | -0.734531 | 1.85378E-02 | -5.49788E-03 | 1.37876E-04 | 9.89693E-05 | 6.08222E-05 | 6.95766E-06 | -3.81889E-06 |
| 8 | -119.382 | -2.55418E-02 | 3.88293E-03 | -8.80418E-05 | -1.42986E-05 | -4.16478E-07 | 8.13481E-08 | -1.59776E-09 |
| 9 | -9.26066 | -2.37298E-02 | 2.48234E-03 | -1.98307E-04 | 9.87774E-06 | 1.2324E-07 | -4.0145E-08 | -1.07759E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.14 | mm | 0.0246 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.69 | mm | 0.0455 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.71 | mm | 0.0457 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.85 | mm | 0.0468 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
