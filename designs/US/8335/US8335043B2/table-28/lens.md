# Miniature camera lens, 6 elements, 5.99 mm, f/2.8

- lens: US8335043B2/table-28
- source: US8335043B2
- example: Table 28, TABLE-US-00028 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: 2.8
- half_field_deg: 39.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 6 elements and 10 aspheric surfaces. The focal length is 5.99 mm at f/2.8, with a half field of
39.2 degrees.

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
- Half field: 39.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.739133 | 1.352 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.161539 | 0.854 | air | asphere |
| 3 | 13.47873 | 0.843 | 1.535 / 56.3 | element 2, asphere |
| 4 | 83.196274 | 0.228 | air | asphere |
| 5 | infinity | 0.07 | air | stop |
| 6 | 17.582431 | 0.773 | 1.514 / 56.8 | element 3, asphere |
| 7 | -43.198583 | 0.07 | air | asphere |
| 8 | 5.219309 | 1.581 | 1.713 / 53.8 | element 4 |
| 9 | -2.684475 | 0.1 | air |  |
| 10 | -6.820585 | 0.752 | 1.65 / 21.4 | element 5, asphere |
| 11 | 3.906764 | 0.734 | air | asphere |
| 12 | 3.335418 | 0.642 | 1.634 / 23.8 | element 6, asphere |
| 13 | 2.915303 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -3.31178 | 5.09197E-02 | -1.36667E-02 | 1.19585E-03 | -4.20931E-05 |
| 2 | -1.65683 | 5.64851E-02 | -2.24879E-02 | -7.53875E-04 | 4.71513E-03 |
| 3 | 90 | 1.11016E-02 | 7.58376E-03 | 1.96215E-03 | 9.57859E-04 |
| 4 | 90 | 3.64673E-02 | 3.20214E-02 | -1.826E-02 | 1.07541E-02 |
| 6 | 135.046 | 2.45638E-02 | -2.40181E-03 | 1.02145E-02 | -4.76411E-03 |
| 7 | 200 | -4.80576E-03 | 2.72471E-03 | -5.36217E-04 | 8.7336E-04 |
| 10 | 10.1071 | -5.1553E-02 | 2.14605E-04 | 1.85824E-03 | -1.06998E-04 |
| 11 | -30.4677 | -1.18999E-02 | -4.43326E-03 | 3.28013E-04 | 7.086E-05 |
| 12 | -71.5274 | -4.07365E-02 | 1.87153E-02 | -3.53806E-03 | 2.27652E-04 |
| 13 | -146.53 | -8.28835E-02 | 2.15322E-02 | -1.4382E-03 | 2.23006E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.024 | printed | TABLE-US-00028 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -33.12 | mm | 0.265 | printed | TABLE-US-00028 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 29.96 | mm | 0.24 | printed | TABLE-US-00028 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.44 | mm | 0.196 | printed | TABLE-US-00028 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.71 | mm | 0.0217 | printed | TABLE-US-00028 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.72 | mm | 0.0298 | printed | TABLE-US-00028 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -89.68 | mm | 0.717 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
