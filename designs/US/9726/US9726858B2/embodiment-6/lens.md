# Miniature camera lens, 6 elements, 6.1 mm, f/2.8

- lens: US9726858B2/embodiment-6
- source: US9726858B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.8
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.1 mm at f/2.8, with a half field of 20 degrees.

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
- Half field: 20.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.511 | air | stop |
| 2 | 1.443 | 0.755 | 1.544 / 55.9 | element 1, asphere |
| 3 | -12.99 | 0.035 | air | asphere |
| 4 | 8.114 | 0.246 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.995 | 0.225 | air | asphere |
| 6 | 65.131 | 0.24 | 1.53 / 55.8 | element 3, asphere |
| 7 | 6.015 | 0.231 | air | asphere |
| 8 | 9.462 | 1.193 | 1.53 / 55.8 | element 4, asphere |
| 9 | 3.053 | 0.431 | air | asphere |
| 10 | 34.515 | 0.354 | 1.544 / 55.9 | element 5, asphere |
| 11 | -3.328 | 0.713 | air | asphere |
| 12 | -1.153 | 0.562 | 1.583 / 30.2 | element 6, asphere |
| 13 | -1.757 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.338 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.16893 | 1.1604E-02 | -5.4101E-03 | 3.7435E-02 | -4.4881E-02 | 2.3439E-02 | 7.8203E-09 |
| 3 | -84.771 | 7.2658E-03 | 1.2022E-01 | -2.0016E-01 | 1.9638E-01 | -8.0749E-02 | 0 |
| 4 | 33.006 | -1.1384E-01 | 3.1013E-01 | -3.6324E-01 | 3.2472E-01 | -1.631E-01 | 0 |
| 5 | 0.31298 | -1.3817E-01 | 4.0136E-01 | -4.9512E-01 | 1.0291E+00 | -6.9173E-01 | 0 |
| 6 | -90 | 5.5111E-02 | 1.1259E-01 | -4.2268E-02 | 1.414E-01 | 3.7814E-02 | -1.7753E-01 |
| 7 | 38.719 | 1.1133E-01 | 1.3082E-01 | -3.666E-01 | 3.8664E-01 | -2.2648E-01 | -1.4794E-08 |
| 8 | -51.077 | -1.292E-02 | 1.4081E-02 | -3.6309E-02 | -1.6925E-02 | 0 | 0 |
| 9 | -8.6335 | -1.2607E-02 | -1.024E-02 | 7.2976E-04 | -3.4278E-03 | 0 | 0 |
| 10 | -1 | -1.4802E-02 | -1.1592E-01 | 7.9716E-02 | -3.2911E-02 | 3.6746E-03 | -1.1429E-03 |
| 11 | -1.3153 | 4.1599E-02 | -1.0045E-01 | 9.6152E-02 | -3.6752E-02 | 5.262E-03 | -2.4013E-04 |
| 12 | -2.6671 | -2.7281E-01 | 3.4374E-01 | -1.7026E-01 | 4.1086E-02 | -3.9531E-03 | -3.843E-05 |
| 13 | -4.6271 | -3.0965E-01 | 2.8242E-01 | -1.3277E-01 | 3.5383E-02 | -5.4164E-03 | 3.856E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.43 | mm | 0.0194 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.21 | mm | 0.0337 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -12.52 | mm | 0.1 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.09 | mm | 0.0727 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.76 | mm | 0.0701 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14 of surfaces 8, 9, 10,
  11 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
