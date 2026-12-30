# Miniature camera lens, 6 elements, 8.51 mm, f/2.2

- lens: US11828919B2/example-1
- source: US11828919B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.51
- f_number: 2.2
- half_field_deg: 16.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 8.51 mm at f/2.2, with a half field of 16.6
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.2 (focal length divided by entrance pupil diameter).
- Half field: 16.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8904 | air | stop |
| 2 | 2.1959 | 1.5134 | 1.544 / 55.93 | element 1, asphere |
| 3 | -17.4170 | 0.0798 | air | asphere |
| 4 | 8.6586 | 0.3 | 1.671 / 19.24 | element 2, asphere |
| 5 | 3.3113 | 0.3843 | air | asphere |
| 6 | 4.1265 | 0.2773 | 1.535 / 55.69 | element 3, asphere |
| 7 | 2.0526 | 0.4061 | air | asphere |
| 8 | 2.4856 | 0.3712 | 1.671 / 19.24 | element 4, asphere |
| 9 | 2.3841 | 1.7086 | air | asphere |
| 10 | -3.6260 | 0.4378 | 1.535 / 55.69 | element 5, asphere |
| 11 | infinity | 0.1964 | air | asphere |
| 12 | infinity | 0.843 | 1.671 / 19.24 | element 6, asphere |
| 13 | -5.6380 | 0.3 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.20 | filter or cover glass |
| 15 | infinity | 0.4682 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 1.192192E-04 | -1.563103E-03 | 9.362656E-04 | -1.838251E-04 | -1.639803E-06 | -8.736075E-06 | 3.764946E-06 | 2.799662E-07 | -1.376557E-07 |
| 3 | 0 | -1.145982E-01 | 3.220774E-01 | -3.933747E-01 | 2.995419E-01 | -1.533414E-01 | 5.38538E-02 | -1.257133E-02 | 1.7564E-03 | -1.105052E-04 |
| 4 | 0 | -2.235091E-01 | 5.545719E-01 | -6.567731E-01 | 4.72807E-01 | -2.207453E-01 | 7.248794E-02 | -1.7924E-02 | 3.111794E-03 | -2.663899E-04 |
| 5 | 0 | -1.530396E-01 | 4.094286E-01 | -4.252277E-01 | 1.670171E-01 | 1.804456E-01 | -3.557961E-01 | 3.053879E-01 | -1.382934E-01 | 2.57784E-02 |
| 6 | 0 | -1.672962E-01 | 4.750172E-01 | -6.542748E-01 | 6.739575E-01 | -5.423778E-01 | 4.046197E-01 | -2.347787E-01 | 7.558076E-02 | -9.419883E-03 |
| 7 | 0 | -2.568779E-01 | 6.123067E-01 | -1.248318E+00 | 2.468468E+00 | -3.84836E+00 | 4.254893E+00 | -2.943266E+00 | 1.094063E+00 | -1.642351E-01 |
| 8 | 0 | -1.01895E-01 | 2.41932E-02 | 4.829894E-01 | -1.911373E+00 | 4.387173E+00 | -6.190039E+00 | 5.291223E+00 | -2.525306E+00 | 5.144859E-01 |
| 9 | 0 | -5.675767E-02 | 3.165572E-01 | -1.455462E+00 | 5.095359E+00 | -1.122063E+01 | 1.559049E+01 | -1.319658E+01 | 6.187461E+00 | -1.225051E+00 |
| 10 | 0 | 6.866677E-03 | -7.275504E-02 | 1.018317E-01 | -7.943904E-02 | 4.074116E-02 | -1.307089E-02 | 2.484084E-03 | -2.550127E-04 | 1.089299E-05 |
| 11 | -1 | -4.391606E-02 | 2.730147E-02 | -5.332272E-02 | 5.496099E-02 | -3.09084E-02 | 9.907116E-03 | -1.753985E-03 | 1.529955E-04 | -4.692569E-06 |
| 12 | -1 | -8.39237E-02 | 1.059527E-01 | -1.166082E-01 | 7.92854E-02 | -3.273086E-02 | 7.874456E-03 | -9.96751E-04 | 4.912315E-05 | 3.204726E-07 |
| 13 | 0 | -7.172579E-02 | 6.227615E-02 | -4.51742E-02 | 2.214168E-02 | -7.312253E-03 | 1.62668E-03 | -2.427388E-04 | 2.276763E-05 | -1.008769E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.51 | mm | 0.034 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.6 deg | 2.56 | mm | 0.0256 | printed | text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent prints A20 of surface 11 as +4.692569E-06. This is a misprint, -4.692569E-06 is used
  here: with the printed sign rays at 80 percent of the field miss each other by 60 to 200
  micrometers, with the other one by 1 or 2.
