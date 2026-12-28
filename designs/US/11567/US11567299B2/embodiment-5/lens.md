# Wide-angle lens, 7 elements, 6.155 mm, f/1.4

- lens: US11567299B2/embodiment-5
- source: US11567299B2
- example: Embodiment 5, TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.155
- f_number: 1.4
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens from the patent "Optical image capturing system". It has 7 elements and 14
aspheric surfaces. The focal length is 6.155 mm at f/1.4, with a half field of 50 degrees.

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
- Half field: 50.0002 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.475 | air | stop |
| 2 | 5.77634861 | 0.444 | 2.001 / 29.13 | element 1, asphere |
| 3 | 146.2510336 | 0.05 | air | asphere |
| 4 | -74.39855163 | 0.2 | 1.583 / 30.2 | element 2, asphere |
| 5 | 6.01802513 | 0.563 | air | asphere |
| 6 | 55.41525935 | 0.2 | 1.661 / 20.4 | element 3, asphere |
| 7 | 15.53253787 | 0.056 | air | asphere |
| 8 | 15.26702094 | 1.559 | 1.565 / 58 | element 4, asphere |
| 9 | -6.856939129 | 1.09 | air | asphere |
| 10 | -3.975311795 | 1.226 | 1.565 / 58 | element 5, asphere |
| 11 | -2.549652024 | 0.05 | air | asphere |
| 12 | -5.173401379 | 0.441 | 1.661 / 20.4 | element 6, asphere |
| 13 | -5.364561431 | 0.261 | air | asphere |
| 14 | 6.913443747 | 1.672 | 1.661 / 20.4 | element 7, asphere |
| 15 | 2.956751638 | 1 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.714 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.02897065 | -1.385427E-03 | -3.601412E-04 | 1.262167E-04 | 1.686048E-05 |
| 3 | 50 | 5.120093E-03 | 4.277908E-04 | -5.879816E-05 | 3.422139E-05 |
| 4 | 50 | 1.69833E-02 | -1.43208E-03 | 1.63649E-04 | -2.180662E-05 |
| 5 | 0.04212522 | 5.106749E-03 | -2.799867E-03 | 4.561104E-04 | -6.278586E-05 |
| 6 | -50 | -1.018539E-02 | 1.643553E-03 | -2.198462E-04 | -1.611634E-05 |
| 7 | -4.76929 | -3.400065E-03 | 3.598361E-04 | 6.914823E-05 | -8.782517E-06 |
| 8 | -5.535137 | 3.633608E-03 | -1.957151E-03 | 3.71146E-04 | -2.730489E-05 |
| 9 | 1.507675 | -2.379723E-03 | -6.714145E-06 | -8.668886E-05 | 9.398548E-06 |
| 10 | 0.3715683 | -1.096273E-03 | -1.481086E-04 | 5.092421E-05 | 2.588285E-06 |
| 11 | -1.423194 | 6.684816E-04 | -1.109912E-04 | -3.460346E-05 | 1.914197E-06 |
| 12 | 1.264969 | 9.439227E-03 | -3.919262E-04 | -2.715683E-06 | 3.58155E-07 |
| 13 | 0.9404701 | 7.977003E-04 | 1.16028E-04 | 4.754389E-06 | -9.742978E-08 |
| 14 | -50 | -7.352762E-03 | -6.052863E-04 | 8.557093E-05 | -2.965355E-06 |
| 15 | -6.060198 | -4.232468E-03 | 1.390499E-04 | -2.724071E-06 | 9.552118E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.155 | mm | 0.0246 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.961 | mm | 0.0477 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.485 | mm | 0.0759 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -32.431 | mm | 0.259 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.567 | mm | 0.0685 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.568 | mm | 0.0765 | printed | TABLE-US-00019 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2822.14 | mm | 22.6 | printed | TABLE-US-00019 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -9.324 | mm | 0.0746 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element3` (calculated -32.7155): printed -32.431 vs -32.716 from the data;
  matches n about 1.667 instead of the printed 1.661.
- **Doubtful value** `f_element6` (calculated -2680.65): nearly powerless meniscus, -2822 vs -2681
  is within the sensitivity to rounding and the index used.
