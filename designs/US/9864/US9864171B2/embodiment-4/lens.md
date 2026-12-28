# Miniature camera lens, 5 elements, 5.43 mm, f/2.3

- lens: US9864171B2/embodiment-4
- source: US9864171B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.43
- f_number: 2.3
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.43 mm at f/2.3, with a half field of 21.7 degrees.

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
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.501 | 0.938 | 1.544 / 55.9 | element 1, asphere |
| 2 | 20.561 | 0.091 | air | asphere |
| 3 | infinity | 0.05 | air | stop |
| 4 | 11.837 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.694 | 0.225 | air | asphere |
| 6 | 9.103 | 0.908 | 1.639 / 23.5 | element 3, asphere |
| 7 | 7.117 | 0.711 | air | asphere |
| 8 | -85.231 | 0.552 | 1.544 / 55.9 | element 4, asphere |
| 9 | 3.772 | 0.086 | air | asphere |
| 10 | 33.31 | 0.7 | 1.639 / 23.5 | element 5, asphere |
| 11 | -51.026 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.472 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.21294 | 3.1247E-03 | 6.2359E-03 | -3.9445E-04 | -1.3298E-03 | 1.8566E-03 | 0 | 0 |
| 2 | 87.422 | -8.8861E-02 | 2.2962E-01 | -2.2481E-01 | 1.0254E-01 | -1.082E-02 | -5.0918E-03 | 0 |
| 4 | 35.541 | -2.7309E-01 | 9.2683E-01 | -1.2703E+00 | 9.6339E-01 | -3.7282E-01 | 4.082E-02 | 0 |
| 5 | 1.7656 | -2.6548E-01 | 9.8791E-01 | -1.3477E+00 | 1.2262E+00 | -4.6229E-01 | 0 | 0 |
| 6 | 11.446 | -9.9085E-02 | 8.4677E-02 | 2.6062E-01 | -5.9796E-01 | 6.0925E-01 | -2.3486E-01 | 0 |
| 7 | 37.524 | -4.4817E-02 | 3.1081E-02 | 4.7386E-02 | -1.0297E-01 | 1.1701E-01 | -5.2777E-02 | 0 |
| 8 | -90 | -1.5622E-01 | -5.3347E-02 | 5.647E-02 | -1.067E-03 | 1.2946E-04 | 2.6063E-04 | -9.8232E-04 |
| 9 | 1.1361 | -1.3659E-01 | 1.0838E-03 | 4.1971E-02 | -3.0126E-02 | 1.0061E-02 | -1.6228E-03 | 7.6843E-05 |
| 10 | 90 | -9.0793E-02 | 9.3259E-02 | -4.9791E-02 | 1.2831E-02 | -2.0463E-03 | 2.2459E-04 | -2.8391E-05 |
| 11 | -84 | -8.2599E-02 | 5.8518E-02 | -2.1863E-02 | 3.7209E-03 | -2.9155E-04 | -5.5992E-06 | 2.3872E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.43 | mm | 0.0217 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.42 | mm | 0.0434 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -62.13 | mm | 0.497 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.62 | mm | 0.053 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 31.64 | mm | 0.253 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
