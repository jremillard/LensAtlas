# Wide-angle lens, 5 elements, 1.72 mm, f/2.44

- lens: US12000991B2/embodiment-3
- source: US12000991B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.72
- f_number: 2.44
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly, imaging apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.72 mm at f/2.44, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.417 | 0.426 | 1.536 / 55.9 | element 1, asphere |
| 2 | 0.8685 | 0.717 | air | asphere |
| 3 | 1.2576 | 0.801 | 1.589 / 29.3 | element 2, asphere |
| 4 | 2.2302 | 0.158 | air | asphere |
| 5 | infinity | 0.006 | air | stop |
| 6 | 2.3781 | 0.628 | 1.544 / 56 | element 3, asphere |
| 7 | -1.332 | 0.013 | air | asphere |
| 8 | infinity | 0.26 | air |  |
| 9 | -9.6783 | 0.332 | 1.686 / 18.4 | element 4, asphere |
| 10 | 1.906 | 0.213 | air | asphere |
| 11 | 1.0295 | 1.117 | 1.544 / 56 | element 5, asphere |
| 12 | 2.7204 | 0.497 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.205 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.36912 | -4.13336E-03 | 7.22859E-03 | -4.57137E-03 | 1.47587E-03 | -2.31644E-04 | 1.26146E-05 | 3.05773E-07 |
| 2 | -0.886093 | -4.65364E-02 | -8.21329E-02 | 2.12123E-01 | -4.09215E-01 | 3.83355E-01 | -1.89341E-01 | 4.81777E-02 |
| 3 | -3.61642 | 2.71902E-02 | -8.2125E-02 | -4.52128E-01 | 7.71248E-01 | -4.42913E-01 | 8.89325E-02 | 0 |
| 4 | 12.7035 | -1.0544E-01 | -1.10893E-01 | -1.11066E-01 | 4.29582E+00 | -8.35028E+00 | 0 | 0 |
| 6 | 1.50864 | -4.07341E-03 | 1.57189E-01 | -1.03518E+00 | 1.39608E+00 | -1.7986E+00 | 9.31117E-01 | 0 |
| 7 | 1.99182 | -1.35881E-01 | -8.33697E-01 | 8.73664E+00 | -4.63626E+01 | 1.32994E+02 | -1.94105E+02 | 1.14412E+02 |
| 9 | 0 | -1.24877E+00 | 5.81588E+00 | -3.58921E+01 | 1.58108E+02 | -5.29546E+02 | 1.2386E+03 | -1.84463E+03 |
| 10 | -80.3733 | -6.45227E-01 | 1.69893E+00 | -3.58721E+00 | 4.76468E+00 | -3.81742E+00 | 1.67854E+00 | -3.0403E-01 |
| 11 | -10.2308 | -1.30477E-01 | 1.97781E-01 | -1.76435E-01 | 9.70443E-02 | -3.38305E-02 | 7.41622E-03 | -9.83201E-04 |
| 12 | -1 | -1.37713E-01 | 7.1965E-02 | -2.26415E-02 | 4.51696E-03 | -1.31025E-03 | 5.52492E-04 | -1.47909E-04 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 2 | -4.89964E-03 | 0 | 0 |
| 3 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 |
| 6 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 |
| 9 | 1.48629E+03 | -4.59723E+02 | 0 |
| 10 | 0 | 0 | 0 |
| 11 | 7.16502E-05 | -2.19509E-06 | 0 |
| 12 | 2.13588E-05 | -1.56208E-06 | 4.5598E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.72 | mm | 0.00688 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.75 | mm | 0.03 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.67 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.47 | mm | 0.0198 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
