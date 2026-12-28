# Miniature camera lens, 5 elements, 6.33 mm, f/2.82

- lens: US9864165B2/embodiment-9
- source: US9864165B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.33
- f_number: 2.82
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 6.33 mm at f/2.82, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.687 | 0.93 | 1.544 / 55.9 | element 1, asphere |
| 2 | -15.93 | 0.046 | air | asphere |
| 3 | infinity | 0.046 | air | stop |
| 4 | -19.768 | 0.399 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.832 | 0.643 | air | asphere |
| 6 | 9.339 | 0.419 | 1.639 / 23.5 | element 3, asphere |
| 7 | -21.534 | 0.506 | air | asphere |
| 8 | -5.085 | 0.35 | 1.544 / 55.9 | element 4, asphere |
| 9 | -22.826 | 0.936 | air | asphere |
| 10 | -3.09 | 0.558 | 1.535 / 55.7 | element 5, asphere |
| 11 | -17.1 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.495 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -4.9381 | 1.2306E-01 | -7.4165E-02 | 7.5628E-02 | -7.2173E-02 | 4.0535E-02 | -9.8933E-03 |
| 2 | 10.013 | -1.1949E-01 | 2.9374E-01 | -4.2786E-01 | 4.1393E-01 | -2.2864E-01 | 5.0837E-02 |
| 4 | 69.603 | -1.6738E-01 | 5.223E-01 | -8.4113E-01 | 9.4486E-01 | -6.1393E-01 | 1.6499E-01 |
| 5 | 6.1302 | -9.6001E-02 | 2.5759E-01 | -3.1805E-01 | 2.9326E-01 | -1.407E-01 | -3.4515E-03 |
| 6 | -24.36 | -7.8012E-02 | 1.2954E-03 | 1.7101E-01 | -1.0782E-01 | 1.8708E-02 | 0 |
| 7 | 90 | -1.0881E-01 | 1.8493E-02 | 8.0405E-02 | 1.255E-02 | -2.0874E-02 | 0 |
| 8 | 14.838 | -1.154E-01 | -1.5883E-01 | 2.5651E-01 | -4.1586E-02 | -6.7489E-02 | 2.5246E-02 |
| 9 | -8.3513 | -3.7376E-02 | -1.237E-01 | 2.0542E-01 | -1.219E-01 | 3.2119E-02 | -3.2178E-03 |
| 10 | 1.4122 | -5.497E-02 | 2.1087E-02 | -1.2114E-02 | 1.069E-02 | -3.5243E-03 | 3.9213E-04 |
| 11 | 29.186 | -9.8164E-02 | 3.3451E-02 | -1.1191E-02 | 3.0596E-03 | -4.9514E-04 | 3.1761E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.33 | mm | 0.0253 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.85 | mm | 0.0308 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.25 | mm | 0.082 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -12.11 | mm | 0.0969 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.15 | mm | 0.0572 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
