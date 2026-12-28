# Miniature camera lens, 5 elements, 4.27 mm, f/2.55

- lens: US8514500B2/embodiment-2
- source: US8514500B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.27
- f_number: 2.55
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Imaging lens system". It has
5 elements and 10 aspheric surfaces. The focal length is 4.27 mm at f/2.55, with a half field of
33.4 degrees.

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
- Half field: 33.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.156 | air | stop |
| 2 | 1.54098 | 0.616 | 1.544 / 55.9 | element 1, asphere |
| 3 | 17.4321 | 0.17 | air | asphere |
| 4 | -23.3754 | 0.24 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.4411 | 0.751 | air | asphere |
| 6 | -0.96021 | 0.434 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.85608 | 0.05 | air | asphere |
| 8 | 3.0848 | 0.689 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.26838 | 0.289 | air | asphere |
| 10 | 15.5683 | 0.511 | 1.544 / 55.9 | element 5, asphere |
| 11 | -13.4387 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.557 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.8518 | 1.27547E-02 | -1.32905E-02 | 6.02863E-03 | -1.6244E-01 | 2.46442E-01 | -2.08496E-01 | 1.82208E-02 |
| 3 | -1 | -1.02863E-01 | -4.88372E-02 | -5.04314E-03 | -3.49738E-02 | -3.80431E-03 | 6.30067E-02 | -5.23746E-02 |
| 4 | -1 | -4.15944E-02 | 8.29281E-02 | -4.17623E-02 | -9.57157E-02 | 2.24983E-01 | -9.07229E-02 | -4.37573E-04 |
| 5 | -88.5059 | 1.11272E-01 | 4.58523E-02 | 1.13394E-01 | -1.15633E-01 | -1.02447E-01 | 2.98226E-01 | -1.27673E-01 |
| 6 | -4.18476 | -3.98601E-01 | 1.87222E-01 | 1.64963E-01 | 1.01572E-02 | -5.17703E-01 | 6.74499E-01 | -3.2345E-01 |
| 7 | -1.34473 | -2.8827E-02 | -3.98363E-02 | 4.74752E-02 | 7.367E-02 | -2.34679E-02 | -3.93583E-02 | 1.67062E-02 |
| 8 | -48.2527 | -6.14676E-02 | 3.47282E-02 | -1.16426E-02 | 1.02889E-03 | 2.02177E-04 | -2.98685E-05 | 0 |
| 9 | -7.45465 | -5.85691E-02 | 1.98032E-02 | -6.10426E-03 | 7.70721E-04 | -8.45191E-06 | -6.04899E-06 | 0 |
| 10 | -16.1975 | -1.12813E-02 | -4.35803E-04 | 5.26464E-04 | 6.73205E-06 | -1.16679E-05 | 0 | 0 |
| 11 | -70 | -1.85327E-02 | 5.28739E-03 | -1.69459E-04 | -3.79865E-05 | -2.13405E-07 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.27 | mm | 0.0171 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.75 | mm | 0.062 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.88 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.57 | mm | 0.0366 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.34 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
