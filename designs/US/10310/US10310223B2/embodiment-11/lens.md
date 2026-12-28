# Miniature camera lens, 6 elements, 9.2 mm, f/2.06

- lens: US10310223B2/embodiment-11
- source: US10310223B2
- example: Embodiment 11, TABLE-US-00040 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.2
- f_number: 2.06
- half_field_deg: 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 9.2 mm at f/2.06, with a half field of 17.5 degrees.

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
- Half field: 17.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.82 | air | stop |
| 2 | 3.504 | 1.6 | 1.544 / 55.9 | element 1, asphere |
| 3 | -16.441 | 0.379 | air | asphere |
| 4 | -11.717 | 0.5 | 1.639 / 23.3 | element 2, asphere |
| 5 | -3.98 | 0.258 | air | asphere |
| 6 | 5.57 | 0.419 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.444 | 2.304 | air | asphere |
| 8 | -9.874 | 0.822 | 1.639 / 23.3 | element 4, asphere |
| 9 | -6.091 | 0.35 | air | asphere |
| 10 | 18.701 | 0.785 | 1.544 / 55.9 | element 5, asphere |
| 11 | -4.141 | 0.692 | air | asphere |
| 12 | -4.312 | 0.48 | 1.515 / 56.5 | element 6, asphere |
| 13 | 28.171 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.958 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.042068 | 4.0771E-04 | -5.1438E-05 | 9.3272E-05 | -2.3444E-05 | 1.9715E-06 | 0 | 0 |
| 3 | 45.253 | 5.2264E-03 | 2.7063E-03 | -1.3517E-03 | 2.6225E-04 | -1.6787E-05 | 0 | 0 |
| 4 | -89.271 | -1.4365E-02 | 1.8692E-02 | -9.1805E-03 | 2.5022E-03 | -3.1397E-04 | 1.3406E-05 | 0 |
| 5 | -16.265 | 2.1959E-02 | -5.4763E-03 | 2.7664E-03 | -1.1933E-03 | 3.9624E-04 | -4.5889E-05 | 0 |
| 6 | -7.906 | 2.4214E-02 | -2.205E-02 | 1.1203E-02 | -3.2983E-03 | 5.8383E-04 | -4.912E-05 | 0 |
| 7 | -1.3194 | -3.0565E-02 | 1.4004E-02 | -3.4527E-03 | 7.9158E-04 | -1.1405E-04 | 0 | 0 |
| 8 | -4.7133 | -1.3025E-02 | 2.1021E-03 | -6.7806E-05 | 1.4425E-05 | -3.2189E-06 | 0 | 0 |
| 9 | -64.132 | -6.323E-02 | 3.5236E-02 | -1.6113E-02 | 4.6547E-03 | -7.8802E-04 | 7.2083E-05 | -2.7634E-06 |
| 10 | 32.665 | -3.9687E-02 | 2.9089E-02 | -1.1151E-02 | 2.2019E-03 | -2.3763E-04 | 1.3747E-05 | -3.3658E-07 |
| 11 | 0.94266 | -1.2164E-02 | 1.5289E-02 | -2.545E-03 | -2.8635E-04 | 1.4163E-04 | -1.6511E-05 | 6.7268E-07 |
| 12 | 0.77892 | -4.3127E-02 | 3.1116E-02 | -7.1692E-03 | 9.3807E-04 | -7.1278E-05 | 2.9419E-06 | -4.9891E-08 |
| 13 | 8.3695 | -4.8918E-02 | 1.8079E-02 | -3.4172E-03 | 4.1418E-04 | -3.437E-05 | 2.0134E-06 | -6.3087E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.2 | mm | 0.051 | printed | TABLE-US-00040 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.47 | mm | 0.0438 | printed | TABLE-US-00040 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.21 | mm | 0.0737 | printed | TABLE-US-00040 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00040 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.95 | mm | 0.184 | printed | TABLE-US-00040 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.31 | mm | 0.0505 | printed | TABLE-US-00040 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.23 | mm | 0.0578 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
