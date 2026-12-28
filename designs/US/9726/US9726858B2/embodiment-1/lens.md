# Miniature camera lens, 6 elements, 6.6 mm, f/2.85

- lens: US9726858B2/embodiment-1
- source: US9726858B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.6
- f_number: 2.85
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.6 mm at f/2.85, with a half field of 16.3 degrees.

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
- Half field: 16.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.616 | air | stop |
| 2 | 1.401 | 0.885 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.705 | 0.074 | air | asphere |
| 4 | 19.967 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.042 | 0.454 | air | asphere |
| 6 | 55.581 | 0.24 | 1.53 / 55.8 | element 3, asphere |
| 7 | 4.126 | 1.345 | air | asphere |
| 8 | -1.523 | 0.27 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.444 | 0.264 | air | asphere |
| 10 | -7.396 | 0.581 | 1.65 / 21.4 | element 5, asphere |
| 11 | -4.895 | 0.131 | air | asphere |
| 12 | -1.157 | 0.2 | 1.535 / 55.7 | element 6, asphere |
| 13 | -7.189 | 0.2 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.254 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.14062 | 1.2898E-02 | -1.1888E-02 | 4.3094E-02 | -5.0838E-02 | 2.2376E-02 | 0 |
| 3 | -24.597 | -1.2643E-03 | 1.0847E-01 | -1.9256E-01 | 1.9036E-01 | -6.9492E-02 | 0 |
| 4 | -90 | -1.1763E-01 | 3.2621E-01 | -3.4642E-01 | 3.2732E-01 | -1.6521E-01 | 0 |
| 5 | 1.4728 | -1.1112E-01 | 4.682E-01 | -5.0545E-01 | 1.0867E+00 | -6.4991E-01 | 0 |
| 6 | 90 | 1.0369E-01 | 1.3229E-01 | 2.0065E-02 | 2.5143E-02 | -1.0907E-01 | 0 |
| 7 | 16.51 | 1.1413E-01 | 1.5192E-01 | -3.0298E-01 | 4.6286E-01 | -3.7086E-01 | 0 |
| 8 | -25.852 | -6.8541E-02 | 2.1741E-02 | 2.7936E-03 | -8.0163E-04 | -1.2918E-03 | 0 |
| 9 | -67.595 | 3.32E-02 | 8.9354E-03 | 2.4797E-03 | -1.1932E-03 | -3.5593E-04 | -2.9943E-04 |
| 10 | 19.876 | 4.6773E-02 | -1.0866E-01 | 8.4133E-02 | -2.978E-02 | 5.5338E-03 | 0 |
| 11 | -3.0145 | 1.3718E-02 | -1.252E-01 | 9.5116E-02 | -3.5972E-02 | 5.7571E-03 | 1.8593E-05 |
| 12 | -52.456 | -3.3785E-01 | 3.468E-01 | -1.7013E-01 | 4.1184E-02 | -3.8257E-03 | -4.387E-07 |
| 13 | 0.62812 | -2.4058E-01 | 2.6195E-01 | -1.3165E-01 | 3.6076E-02 | -5.3941E-03 | 3.3997E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.6 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.57 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 24.02 | mm | 0.192 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 20.42 | mm | 0.163 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
