# Miniature camera lens, 6 elements, 2.79 mm, f/2

- lens: US9256054B2/embodiment-9
- source: US9256054B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.79
- f_number: 2
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.79 mm at f/2,
with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.693 | 0.367 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.894 | 0.103 | air | asphere |
| 3 | infinity | -0.068 | air | stop |
| 4 | 2.476 | 0.258 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.352 | 0.064 | air | asphere |
| 6 | 1.425 | 0.267 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.462 | 0.204 | air | asphere |
| 8 | -3.968 | 0.378 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.434 | 0.293 | air | asphere |
| 10 | -1.668 | 0.269 | 1.614 / 25.6 | element 5, asphere |
| 11 | -2.154 | 0.089 | air | asphere |
| 12 | 1.227 | 0.45 | 1.535 / 55.7 | element 6, asphere |
| 13 | 0.818 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.84929 | -1.0388E-01 | 3.2837E-02 | -4.5857E-01 | 8.3201E-01 | -7.5385E-01 | 3.197E-01 | 0 |
| 2 | -7.2264 | -2.6015E-01 | -4.6844E-01 | 1.4128E+00 | 2.1634E-01 | -3.7016E+00 | 3.2068E+00 | 0 |
| 4 | -3.0669 | 1.9847E-04 | -3.7348E-01 | 5.7214E-01 | 2.4641E+00 | -6.3929E+00 | 4.6229E+00 | 0 |
| 5 | -29.049 | -1.5477E-01 | 8.6446E-02 | -1.548E+00 | 3.4355E+00 | -3.4714E+00 | 2.6868E+00 | 0 |
| 6 | -2.1037 | -4.4552E-01 | -2.1279E-01 | -1.1731E+00 | 3.7018E-01 | 5.8355E+00 | -4.8722E+00 | 0 |
| 7 | -1.3655 | -1.0692E-01 | 5.7768E-02 | -3.0521E+00 | 1.0008E+01 | -1.3385E+01 | 6.1135E+00 | 0 |
| 8 | 7.4059 | 6.9639E-02 | -4.1058E-02 | 1.9032E+00 | -3.4299E+00 | -1.076E+00 | 8.5057E+00 | -7.226E+00 |
| 9 | 0.072242 | 2.7215E-02 | -5.278E-01 | 2.5752E+00 | -4.9078E+00 | 5.5839E+00 | -2.409E+00 | 0 |
| 10 | -7.9163 | 3.4624E-01 | -2.3406E+00 | 8.4986E+00 | -2.2947E+01 | 3.8021E+01 | -3.3948E+01 | 1.218E+01 |
| 11 | -39.425 | -5.6862E-01 | 2.1777E+00 | -5.7763E+00 | 9.0096E+00 | -8.0518E+00 | 3.7858E+00 | -7.2473E-01 |
| 12 | -18.289 | -4.8661E-01 | 3.137E-01 | -6.8242E-02 | -3.4123E-03 | 2.5436E-03 | 3.8527E-04 | 2.2197E-04 |
| 13 | -5.6714 | -2.4421E-01 | 1.5715E-01 | -6.4721E-02 | 1.0999E-02 | 2.2042E-04 | -1.8541E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.79 | mm | 0.0112 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.9 | mm | 0.0552 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 15.77 | mm | 0.126 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.16 | mm | 0.185 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.29 | mm | 0.122 | printed | TABLE-US-00024 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.46 | mm | 0.0597 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
