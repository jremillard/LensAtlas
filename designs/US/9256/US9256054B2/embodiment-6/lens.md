# Miniature camera lens, 6 elements, 2.68 mm, f/2.1

- lens: US9256054B2/embodiment-6
- source: US9256054B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.68
- f_number: 2.1
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly and image
capturing device". It has 6 elements and 12 aspheric surfaces. The focal length is 2.68 mm at f/2.1,
with a half field of 40.2 degrees.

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
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.598 | 0.414 | 1.535 / 56.3 | element 1, asphere |
| 2 | 2.519 | 0.134 | air | asphere |
| 3 | infinity | -0.079 | air | stop |
| 4 | 1.449 | 0.255 | 1.514 / 56.8 | element 2, asphere |
| 5 | 3.021 | 0.218 | air | asphere |
| 6 | -23.975 | 0.242 | 1.65 / 21.4 | element 3, asphere |
| 7 | -23.557 | 0.092 | air | asphere |
| 8 | -1.739 | 0.484 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.072 | 0.077 | air | asphere |
| 10 | -3.827 | 0.28 | 1.614 / 25.6 | element 5, asphere |
| 11 | -5.61 | 0.175 | air | asphere |
| 12 | 1.376 | 0.45 | 1.64 / 23.3 | element 6, asphere |
| 13 | 0.819 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.384 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.34697 | -6.2476E-02 | 6.5784E-02 | -3.8749E-01 | 7.2325E-01 | -8.5607E-01 | 5.0198E-01 | 0 |
| 2 | -3.3909 | -3.3634E-01 | 2.4942E-01 | 3.2578E-01 | -2.1086E-01 | -1.7647E+00 | 3.3146E+00 | 0 |
| 4 | -7.739 | -4.0924E-02 | -1.8887E-01 | 4.2851E-01 | 2.3433E+00 | -8.9537E+00 | 1.1443E+01 | 0 |
| 5 | 12.478 | -1.7755E-01 | -5.1679E-01 | -6.5015E-01 | 3.5393E+00 | -9.4711E+00 | 1.1007E+01 | 0 |
| 6 | 20 | -2.8524E-01 | -4.7835E-01 | -1.6576E+00 | -5.1907E-01 | 4.3439E+00 | 1.2657E+00 | 0 |
| 7 | 20 | -1.0923E-01 | 5.8081E-01 | -3.4062E+00 | 8.7443E+00 | -1.1837E+01 | 5.9517E+00 | 0 |
| 8 | 2.512 | 5.0852E-02 | 5.3635E-01 | 1.4124E+00 | -3.2404E+00 | -1.5876E+00 | 7.2242E+00 | -4.0324E+00 |
| 9 | -0.24967 | -1.7781E-03 | -6.7907E-01 | 2.7922E+00 | -5.1908E+00 | 4.9727E+00 | -1.4871E+00 | 0 |
| 10 | -6.6147 | 2.7557E-01 | -1.9893E+00 | 8.0609E+00 | -2.3312E+01 | 3.8387E+01 | -3.3221E+01 | 1.1553E+01 |
| 11 | -2.4683 | -3.8514E-01 | 1.9871E+00 | -5.835E+00 | 9.0812E+00 | -8.0229E+00 | 3.7684E+00 | -7.2615E-01 |
| 12 | -28.576 | -5.0735E-01 | 2.9932E-01 | -5.0191E-02 | -1.0767E-02 | 2.3767E-03 | 2.2014E-03 | -8.9409E-04 |
| 13 | -6.6732 | -2.4873E-01 | 1.6037E-01 | -7.0133E-02 | 1.7525E-02 | -2.2951E-03 | 1.1865E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.68 | mm | 0.0107 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.06 | mm | 0.0565 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.14 | mm | 0.0411 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1694.54 | mm | 13.6 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.21 | mm | 0.0337 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -20.86 | mm | 0.167 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.62 | mm | 0.037 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
