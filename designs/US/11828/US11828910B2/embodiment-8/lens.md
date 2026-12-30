# Wide-angle lens, 5 elements, 2.92 mm, f/2.42

- lens: US11828910B2/embodiment-8
- source: US11828910B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.42
- half_field_deg: 45.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image lens assembly, imaging
apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is
2.92 mm at f/2.42, with a half field of 45.1 degrees.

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
- Half field: 45.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.009 | air | stop |
| 2 | 1.987 | 0.665 | 1.545 / 56.1 | element 1, asphere |
| 3 | 103.236 | 0.08 | air | asphere |
| 4 | infinity | 0.185 | air |  |
| 5 | 8.922 | 0.2 | 1.686 / 18.4 | element 2, asphere |
| 6 | 4.785 | 0.203 | air | asphere |
| 7 | -40.233 | 0.329 | 1.566 / 37.4 | element 3, asphere |
| 8 | 1.848 | 0.113 | air | asphere |
| 9 | 1.73 | 0.563 | 1.544 / 56 | element 4, asphere |
| 10 | -1.077 | 0.293 | air | asphere |
| 11 | 4.285 | 0.338 | 1.545 / 56.1 | element 5, asphere |
| 12 | 0.747 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.222 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -12.458 | 1.2354E-01 | 1.5094E-01 | -2.7383E+00 | 1.0529E+01 | -1.8915E+01 | 1.295E+01 | 0 |
| 3 | 0 | -1.6593E-01 | -3.0381E-01 | 1.0891E+00 | -3.13E+00 | 5.4809E+00 | -3.5793E+00 | 0 |
| 5 | 0 | -2.223E-01 | -5.037E-01 | 2.3256E-01 | 3.4138E-01 | 2.1254E+00 | -2.4102E+00 | 0 |
| 6 | 14.063 | -1.1529E-02 | -6.7189E-01 | 1.2813E+00 | -1.4466E+00 | 1.3973E+00 | -6.1376E-01 | 0 |
| 7 | 0 | -3.7376E-01 | 9.3812E-01 | -1.1749E+00 | 2.3908E-01 | 1.3551E+00 | -2.1557E+00 | 1.5587E+00 |
| 8 | -12.885 | -4.623E-01 | -5.0189E-01 | 3.523E+00 | -9.5414E+00 | 1.5664E+01 | -1.5967E+01 | 9.798E+00 |
| 9 | -1.2787 | 8.3945E-02 | -1.1212E+00 | 3.1104E+00 | -5.4948E+00 | 6.491E+00 | -5.2229E+00 | 2.8539E+00 |
| 10 | -1 | 6.1823E-01 | -8.2248E-01 | 1.0972E+00 | -1.1378E+00 | 8.0423E-01 | -3.7674E-01 | 1.1514E-01 |
| 11 | 0.35039 | -4.8727E-01 | 4.6632E-03 | 7.692E-01 | -1.141E+00 | 9.4478E-01 | -5.1294E-01 | 1.9004E-01 |
| 12 | -4.3978 | -3.5776E-01 | 3.8211E-01 | -2.6007E-01 | 1.101E-01 | -2.339E-02 | -2.1399E-03 | 3.1888E-03 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 7 | -4.6266E-01 | 0 | 0 | 0 | 0 |
| 8 | -3.2804E+00 | 4.5603E-01 | 0 | 0 | 0 |
| 9 | -1.0362E+00 | 2.3848E-01 | -3.1434E-02 | 1.806E-03 | -1.6946E-06 |
| 10 | -2.2064E-02 | 2.4037E-03 | -1.134E-04 | 0 | 0 |
| 11 | -4.8337E-02 | 8.3033E-03 | -9.2027E-04 | 5.9389E-05 | 0 |
| 12 | -1.0671E-03 | 1.976E-04 | -2.1779E-05 | 1.3392E-06 | -3.5449E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.34 | mm | 0.123 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.31 | mm | 0.0105 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.72 | mm | 0.0138 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A26 of surfaces 9, 11 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
