# Wide-angle lens, 6 elements, 2.74 mm, f/2.25

- lens: US10082646B2/embodiment-6
- source: US10082646B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.74
- f_number: 2.25
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.74 mm at f/2.25, with a half field of 50 degrees.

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
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.048 | air | stop |
| 2 | 2.326 | 0.324 | 1.559 / 40.4 | element 1, asphere |
| 3 | 6.312 | 0.1 | air | asphere |
| 4 | -6.095 | 0.436 | 1.544 / 56 | element 2, asphere |
| 5 | -1.639 | 0.03 | air | asphere |
| 6 | 2.993 | 0.24 | 1.671 / 19.5 | element 3, asphere |
| 7 | 1.762 | 0.357 | air | asphere |
| 8 | -1.385 | 0.398 | 1.584 / 28.2 | element 4, asphere |
| 9 | -12.806 | 0.03 | air | asphere |
| 10 | 2.262 | 0.89 | 1.544 / 56 | element 5, asphere |
| 11 | -0.599 | 0.03 | air | asphere |
| 12 | 14.37 | 0.35 | 1.559 / 40.4 | element 6, asphere |
| 13 | 0.604 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.289 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 9.2769 | -1.4584E-01 | -5.2796E-01 | 6.4427E-01 | -9.6969E-01 | -2.0668E+00 | 1.1443E+00 | 0 |
| 3 | -1.1474 | -8.598E-02 | -3.2092E-01 | -6.9457E-01 | 4.621E-01 | 4.175E-01 | 1.0412E-01 | 0 |
| 4 | -20.96 | 1.2983E-01 | -3.6262E-01 | 4.5894E-01 | -2.8415E+00 | 4.8672E+00 | 1.7959E-01 | -3.0418E+00 |
| 5 | -1.5429 | 7.4582E-02 | -1.9666E-01 | 1.0092E-01 | 9.3734E-01 | -2.3539E+00 | 2.2692E+00 | -9.9686E-01 |
| 6 | -76.61 | 5.5174E-02 | -1.3726E+00 | 3.1317E+00 | -4.8551E+00 | 4.0521E+00 | -1.6015E+00 | 1.4578E-01 |
| 7 | -13.904 | 4.7413E-02 | -4.8618E-01 | 9.2749E-01 | -1.0499E+00 | 7.3512E-01 | -2.9942E-01 | 5.2467E-02 |
| 8 | -5.6464 | 1.1826E-01 | -5.5031E-01 | 1.1563E+00 | -9.2846E-01 | 2.1688E-01 | 8.1177E-02 | -3.6558E-02 |
| 9 | 83.777 | -2.6741E-01 | 7.0317E-01 | -1.5574E+00 | 1.889E+00 | -1.3597E+00 | 5.4207E-01 | -8.8641E-02 |
| 10 | -89.995 | -9.7092E-02 | 1.8932E-01 | -1.8677E-01 | 1.0657E-01 | -3.4047E-02 | 4.8237E-03 | -1.5094E-04 |
| 11 | -3.6289 | -1.4285E-01 | 2.9742E-02 | 1.8762E-01 | -1.5501E-01 | 5.2001E-02 | -8.2142E-03 | 5.0452E-04 |
| 12 | -6.8727 | -1.1134E-01 | 4.0244E-02 | -2.545E-02 | 1.42E-02 | -4.1124E-03 | 5.9152E-04 | -3.4169E-05 |
| 13 | -5.2264 | -8.3325E-02 | 2.7389E-02 | -5.6426E-03 | 4.8561E-04 | 3.293E-05 | -1.0566E-05 | 6.2438E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.74 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.41 | mm | 0.0513 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.93 | mm | 0.0554 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.69 | mm | 0.0215 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.98 | mm | 0.00784 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.14 | mm | 0.00912 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
