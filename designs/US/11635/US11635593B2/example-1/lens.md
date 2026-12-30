# Wide-angle lens, 6 elements, 1.52 mm, f/2.27

- lens: US11635593B2/example-1
- source: US11635593B2
- example: Example 1, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.52
- f_number: 2.27
- half_field_deg: 60.43
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.52 mm at f/2.27, with a half field
of 60.43 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0635 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.43 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.784 | 0.277 | 1.544 / 56.11 | element 1, asphere |
| 2 | 1.089 | 0.48 | air | asphere |
| 3 | 1.428 | 0.288 | 1.661 / 20.35 | element 2, asphere |
| 4 | 1.689 | 0.127 | air | asphere |
| 5 | 2.423 | 0.489 | 1.544 / 56.11 | element 3, asphere |
| 6 | -1.779 | 0.119 | air | asphere |
| 7 | 4.929 | 0.24 | 1.661 / 20.35 | element 4, asphere |
| 8 | 2.246 | 0.135 | air | asphere |
| 9 | -10.002 | 0.76 | 1.544 / 56.11 | element 5, asphere |
| 10 | -0.651 | 0.076 | air | asphere |
| 11 | 1.513 | 0.34 | 1.639 / 23.52 | element 6, asphere |
| 12 | 0.607 | 0.306 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.624 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.52228E-01 | -4.57367E-01 | 5.54815E-01 | -4.43051E-01 | 2.08686E-01 | -4.4677E-02 | 0 |
| 2 | 0 | 4.82462E-01 | -2.7532E-01 | -4.31932E-01 | 2.93776E+00 | -4.36257E+00 | 1.91316E+00 | 0 |
| 3 | 0 | -2.01547E-01 | -8.14268E-02 | -1.28672E+00 | 4.77938E+00 | -3.65505E+00 | 0 | 0 |
| 4 | 0 | -7.40746E-02 | -1.99421E-01 | 3.06977E-01 | 1.17718E+01 | -1.33441E+01 | 0 | 0 |
| 5 | -4.823 | -1.12792E-02 | 8.40112E-01 | -1.85087E+01 | 1.42801E+02 | -5.59146E+02 | 7.85652E+02 | 0 |
| 6 | 6.408 | -7.28042E-01 | 1.7029E+00 | -5.51765E+00 | -7.27612E-01 | 3.33137E+01 | -6.02001E+01 | 0 |
| 7 | 0 | -1.32354E+00 | 2.41577E+00 | -1.11894E+01 | 3.6398E+01 | -8.30887E+01 | 7.26161E+01 | 0 |
| 8 | -30.94 | -3.73681E-01 | 1.42649E-01 | 8.40185E-01 | -2.19014E+00 | 1.94169E+00 | -5.69101E-01 | 0 |
| 9 | 99 | 6.66785E-02 | -4.61831E-01 | 1.39346E+00 | -1.95226E+00 | 1.36069E+00 | -3.65587E-01 | 0 |
| 10 | -0.7458 | 8.6666E-01 | -2.11698E+00 | 4.36311E+00 | -5.36845E+00 | 3.62156E+00 | -9.62811E-01 | 0 |
| 11 | 0 | -5.14975E-01 | 6.76306E-02 | 3.97418E-01 | -5.82852E-01 | 3.26641E-01 | -7.41583E-02 | 4.43995E-03 |
| 12 | -4.282 | -2.80838E-01 | 2.31316E-01 | -1.34749E-01 | 4.35661E-02 | -6.66171E-03 | 8.48645E-05 | 6.50383E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.52 | mm | 0.00608 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says only that it is between the second and the third lens.
