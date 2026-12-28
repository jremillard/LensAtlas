# Miniature camera lens, 5 elements, 2.214 mm, f/1.8301

- lens: US9684150B2/embodiment-4
- source: US9684150B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.214
- f_number: 1.8301
- half_field_deg: 39.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.214 mm at
f/1.83, with a half field of 39.02 degrees.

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
- Half field: 39.0158 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop |
| 2 | 1.319856157 | 0.392 | 1.535 / 56.07 | element 1, asphere |
| 3 | 97.27161829 | 0.056 | air | asphere |
| 4 | infinity | 0 | air |  |
| 5 | 2.08181587 | 0.182 | 1.642 / 22.46 | element 2, asphere |
| 6 | 1.084738902 | 0.169 | air | asphere |
| 7 | 2.148374593 | 0.272 | 1.535 / 56.07 | element 3, asphere |
| 8 | 5.207834769 | 0.245 | air | asphere |
| 9 | -1.727207623 | 0.362 | 1.535 / 56.07 | element 4, asphere |
| 10 | -0.512074191 | 0.03 | air | asphere |
| 11 | 2.756895155 | 0.325 | 1.544 / 55.53 | element 5, asphere |
| 12 | 0.526918867 | 0.184 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.13 |  |
| 14 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.873074 | 4.182642E-01 | -9.007302E-01 | 6.562469E-01 | 4.776581E+00 | -3.194586E+01 | 8.94278E+01 | -1.336829E+02 |
| 3 | 1128.56 | -9.955889E-01 | 5.524404E+00 | -1.242678E+01 | -3.665508E+01 | 2.557769E+02 | -5.249939E+02 | 3.812455E+02 |
| 5 | -80.69214 | -7.861613E-01 | 4.416204E+00 | -5.660714E+00 | -5.05444E+01 | 2.313746E+02 | -3.87761E+02 | 2.311124E+02 |
| 6 | -13.66661 | -1.720934E-01 | 2.068884E+00 | -5.926265E+00 | 7.743336E+00 | -2.018253E+01 | 6.045431E+01 | -6.836498E+01 |
| 7 | -54.242 | -6.057671E-03 | -1.073101E+00 | -4.244115E+00 | 5.237343E+01 | -1.971893E+02 | 3.568213E+02 | -2.503223E+02 |
| 8 | -208.6725 | -5.020523E-02 | -4.314041E-01 | -3.323453E+00 | 1.830206E+01 | -5.286698E+01 | 7.459554E+01 | -3.279505E+01 |
| 9 | 1.192571 | 5.768865E-01 | -4.904417E+00 | 4.104439E+01 | -2.256471E+02 | 7.981593E+02 | -1.803021E+03 | 2.480124E+03 |
| 10 | -3.402716 | -2.509288E-01 | -1.125075E+00 | 1.038892E+01 | -3.84438E+01 | 9.043555E+01 | -1.271533E+02 | 1.002431E+02 |
| 11 | -27.32118 | -7.455428E-01 | 1.401397E+00 | -2.896999E+00 | 4.807534E+00 | -5.028832E+00 | 3.246259E+00 | -1.26809E+00 |
| 12 | -5.754112 | -5.035431E-01 | 8.546452E-01 | -1.311207E+00 | 1.453903E+00 | -1.125726E+00 | 5.894328E-01 | -1.983446E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.643671E+01 | 8.184834E+01 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | -1.87196E+03 | 5.884371E+02 |
| 10 | -4.026377E+01 | 6.23929E+00 |
| 11 | 2.758064E-01 | -2.566111E-02 |
| 12 | 3.846234E-02 | -3.218634E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.21445 | mm | 0.00886 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.49115 | mm | 0.0199 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.76818 | mm | 0.0301 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.61306 | mm | 0.0529 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.22932 | mm | 0.00983 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.25825 | mm | 0.0101 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  aspheric terms.
- **Doubtful value** `f_element2` (calculated -3.79892): patent's element focal lengths are for its
  555 nm reference wavelength, indices are d-line.
