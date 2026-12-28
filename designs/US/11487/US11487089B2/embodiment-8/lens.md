# Miniature camera lens, 5 elements, 3.38 mm, f/2.25

- lens: US11487089B2/embodiment-8
- source: US11487089B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.38
- f_number: 2.25
- half_field_deg: 40.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.38 mm at f/2.25, with a
half field of 40.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.253 | air | stop |
| 2 | 1.09 | 0.576 | 1.545 / 56.1 | element 1, asphere |
| 3 | 4.124 | 0.062 | air | asphere |
| 4 | -22.901 | 0.171 | 1.686 / 18.4 | element 2, asphere |
| 5 | 5.304 | 0.106 | air | asphere |
| 6 | infinity | 0.109 | air |  |
| 7 | 25.963 | 0.222 | 1.686 / 18.4 | element 3, asphere |
| 8 | -228.833 | 0.228 | air | asphere |
| 9 | infinity | 0.273 | air |  |
| 10 | -16.392 | 0.403 | 1.566 / 37.4 | element 4, asphere |
| 11 | -2.177 | 0.341 | air | asphere |
| 12 | -9.03 | 0.356 | 1.544 / 56 | element 5, asphere |
| 13 | 1.634 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -9.4464E-03 | -5.2099E-02 | 9.0945E-02 | -4.8303E-01 | 7.3317E-01 | -7.9792E-01 | 0 |
| 3 | 0 | -2.9435E-01 | 1.5954E-01 | 1.8095E+00 | -3.5319E+00 | -2.2455E+00 | 5.4376E+00 | 0 |
| 4 | 0 | -2.2411E-01 | 1.5954E+00 | -1.5143E+00 | 1.4218E+00 | -5.8163E+00 | 6.8951E+00 | 0 |
| 5 | 0 | -5.217E-02 | 1.6532E+00 | -1.9377E+00 | -5.6414E-01 | 7.5392E+00 | -7.522E+00 | 0 |
| 7 | 0 | -6.2583E-01 | 1.8984E+00 | -1.8923E+01 | 1.1281E+02 | -3.8444E+02 | 7.0062E+02 | -5.6388E+02 |
| 8 | 0 | -3.3798E-01 | -1.2977E+00 | 1.4004E+01 | -8.7136E+01 | 3.404E+02 | -8.312E+02 | 1.228E+03 |
| 10 | 0 | 8.8722E-02 | -3.6693E-01 | -2.2994E-01 | 1.9858E+00 | -3.9652E+00 | 4.1134E+00 | -2.3258E+00 |
| 11 | -1 | 3.2137E-01 | -6.6022E-01 | 7.5236E-01 | -4.7587E-01 | 1.6473E-01 | -3.1703E-02 | 6.2728E-03 |
| 12 | 0 | -1.2425E-01 | -3.5059E-01 | 7.3474E-01 | -5.9052E-01 | 2.636E-01 | -7.0993E-02 | 1.1504E-02 |
| 13 | -1 | -3.6904E-01 | 2.244E-01 | -9.8451E-02 | 3.1041E-02 | -7.8172E-03 | 1.7967E-03 | -3.6166E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 7 | 7.2194E+01 | 0 |
| 8 | -9.9897E+02 | 3.4199E+02 |
| 10 | 6.7641E-01 | -7.9243E-02 |
| 11 | -1.9383E-03 | 2.7585E-04 |
| 12 | -1.0345E-03 | 3.9656E-05 |
| 13 | 4.8011E-05 | -2.7719E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.38 | mm | 0.0135 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.55 | mm | 0.0204 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.26 | mm | 0.0501 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34 | mm | 0.272 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.51 | mm | 0.0201 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
