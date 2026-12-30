# Wide-angle lens, 6 elements, 1.64 mm, f/2.43

- lens: US11194127B2/embodiment-4
- source: US11194127B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.64
- f_number: 2.43
- half_field_deg: 78
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 1.64 mm at f/2.43, with a half field of 78 degrees.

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
- Half field: 78.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.532 | 0.28 | 1.545 / 56.1 | element 1, asphere |
| 2 | 5.326 | 0.534 | air | asphere |
| 3 | 3.13 | 0.266 | 1.669 / 19.4 | element 2, asphere |
| 4 | 6.139 | 0.28 | air | asphere |
| 5 | 9.166 | 0.752 | 1.544 / 56 | element 3, stop, asphere |
| 6 | -0.898 | 0.035 | air | asphere |
| 7 | 3.344 | 0.25 | 1.669 / 19.4 | element 4, asphere |
| 8 | 1.338 | 0.435 | air | asphere |
| 9 | -3.058 | 1.091 | 1.544 / 56 | element 5, asphere |
| 10 | -0.868 | 0.03 | air | asphere |
| 11 | 1.006 | 0.34 | 1.657 / 20.4 | element 6, asphere |
| 12 | 0.566 | 0.6 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.245 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.58735 | 3.376E-01 | -2.7338E-01 | 1.8221E-01 | -8.0369E-02 | 2.1852E-02 | -3.3044E-03 | 2.1488E-04 |
| 2 | -89.414 | 3.2806E-01 | 2.3905E-01 | -1.1079E+00 | 1.7795E+00 | -1.1836E+00 | 2.6682E-01 | 0 |
| 3 | -11.644 | -2.7205E-02 | 2.7059E-01 | -5.8434E-01 | 2.9495E-01 | 0 | 0 | 0 |
| 4 | -77.102 | 7.1257E-02 | 9.7925E-02 | -4.6462E-01 | 3.0882E-01 | 0 | 0 | 0 |
| 5 | -2.0476 | -7.1674E-02 | -2.4716E-01 | -4.4775E-01 | -1.0722E+00 | 0 | 0 | 0 |
| 6 | -0.23028 | 7.5193E-02 | -7.2649E-01 | 1.0747E+01 | -6.1226E+01 | 1.6866E+02 | -2.3421E+02 | 1.2877E+02 |
| 7 | -2.7207 | -6.3029E-01 | 1.3904E+00 | -2.0099E+00 | -7.2498E-01 | 6.8509E+00 | -9.3784E+00 | 4.2517E+00 |
| 8 | -2.7421 | -5.321E-01 | 1.0719E+00 | -1.5641E+00 | 1.527E+00 | -9.5023E-01 | 3.3858E-01 | -5.2709E-02 |
| 9 | 2.368 | 2.1829E-01 | -4.1759E-01 | 6.3066E-01 | -5.3346E-01 | 2.5283E-01 | -6.2383E-02 | 6.2531E-03 |
| 10 | -1.2812 | 1.2378E-01 | -3.845E-02 | -1.6279E-01 | 2.4478E-01 | -1.3613E-01 | 3.4313E-02 | -3.2779E-03 |
| 11 | -7.3768 | -1.2517E-01 | -5.1318E-02 | 8.3601E-02 | -4.2511E-02 | 1.0983E-02 | -1.4244E-03 | 7.3473E-05 |
| 12 | -3.3833 | -1.8686E-01 | 1.1622E-01 | -5.0119E-02 | 1.3959E-02 | -2.3947E-03 | 2.2566E-04 | -8.8343E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.64 | mm | 0.00656 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.22 | mm | 0.0738 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.55 | mm | 0.0124 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.89 | mm | 0.0151 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.84 | mm | 0.0227 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A12, A14, A16 of surfaces 1, 2,
  4, 5 are placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, stop.
