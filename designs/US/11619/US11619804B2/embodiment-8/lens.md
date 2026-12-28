# Wide-angle lens, 6 elements, 2.69 mm, f/1.85

- lens: US11619804B2/embodiment-8
- source: US11619804B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 1.85
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.69 mm at f/1.85, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.424 | 1.545 / 56 | element 1, asphere |
| 2 | -25.114 | 0.03 | air | asphere |
| 3 | 1.597 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 4 | 1.707 | 0.126 | air | asphere |
| 5 | infinity | 0.096 | air | stop |
| 6 | 9.884 | 0.555 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.275 | -0.304 | air | asphere |
| 8 | infinity | 0.475 | air |  |
| 9 | -2.86 | 0.27 | 1.66 / 20.4 | element 4, asphere |
| 10 | -28.374 | 0.305 | air | asphere |
| 11 | -2.553 | 0.675 | 1.544 / 55.9 | element 5, asphere |
| 12 | -0.702 | 0.03 | air | asphere |
| 13 | 1.945 | 0.484 | 1.544 / 55.9 | element 6, asphere |
| 14 | 0.636 | 0.874 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -90 | 1.0451E-01 | -5.1979E-02 | 2.9485E-02 | -7.8213E-03 | 7.1094E-05 | 1.666E-04 | 0 |
| 2 | 85.019 | 1.1891E-01 | -7.7672E-02 | 3.2675E-02 | -2.3387E-02 | 1.3928E-02 | -3.0511E-03 | 0 |
| 3 | -2.8204 | -1.0826E-01 | -5.5452E-02 | 1.2091E-01 | -8.6935E-01 | 1.455E+00 | -6.7667E-01 | 0 |
| 4 | -9.8468 | -1.6082E-02 | 1.1325E-01 | -1.8525E+00 | 6.624E+00 | -1.1529E+01 | 9.1114E+00 | 0 |
| 6 | 53.933 | -5.0105E-02 | 2.406E-01 | -2.4516E+00 | 1.0346E+01 | -2.2846E+01 | 2.3927E+01 | -8.857E+00 |
| 7 | 2.3662 | -2.2565E-01 | -4.8752E-01 | 4.0769E+00 | -1.5658E+01 | 3.1554E+01 | -3.3024E+01 | 1.3936E+01 |
| 9 | 8.7996 | -6.4638E-01 | 6.2025E-01 | -1.1422E+00 | 2.8611E+00 | -4.3173E+00 | 2.6876E+00 | 1.4869E-01 |
| 10 | 90 | -4.1353E-01 | 3.8798E-01 | -1.7661E-01 | -1.231E-01 | 2.042E-01 | -1.4181E-01 | 6.2949E-02 |
| 11 | -5.1238 | 3.98E-02 | -2.4143E-01 | 4E-01 | -2.9144E-01 | 7.8185E-02 | 6.868E-03 | -4.5421E-03 |
| 12 | -4.1339 | -3.9836E-01 | 6.7376E-01 | -9.4006E-01 | 8.5471E-01 | -4.1395E-01 | 9.8627E-02 | -9.1234E-03 |
| 13 | -7.6767 | -1.175E-01 | 4.1003E-02 | -1.3285E-02 | 3.9961E-03 | -7.3928E-04 | 7.006E-05 | -2.628E-06 |
| 14 | -4.41 | -7.6718E-02 | 3.0062E-02 | -9.8481E-03 | 2.1527E-03 | -2.9146E-04 | 2.1698E-05 | -6.6509E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 41 | mm | 0.328 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 20.57 | mm | 0.165 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.46 | mm | 0.0277 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.84 | mm | 0.0387 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.58 | mm | 0.0126 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
