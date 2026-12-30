# Miniature camera lens, 5 elements, 0.89 mm, f/2

- lens: US9036269B2/example-3
- source: US9036269B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.89
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM CORPORATION from the patent "Imaging lens and imaging
apparatus". It has 5 elements and 8 aspheric surfaces. The focal length is 0.89 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.15 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.751 | 1.373 | 1.7725 / 49.6 | element 1 |
| 2 | 3.926 | 2.881 | air |  |
| 3 | -1.193 | 1.079 | 1.53391 / 55.9 | element 2, asphere |
| 4 | -6.7 | 0.435 | air | asphere |
| 5 | 3.373 | 1.952 | 1.61399 / 25.5 | element 3, asphere |
| 6 | -26.519 | 0.3 | air | asphere |
| 7 | infinity | 0.049 | air | stop |
| 8 | 9.686 | 1.434 | 1.53391 / 55.9 | element 4, asphere |
| 9 | -0.665 | 0.078 | air | asphere |
| 10 | -0.736 | 0.441 | 1.61399 / 25.5 | element 5, asphere |
| 11 | -1.271 | 2.003621 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -1 | 3.52875E-01 | -1.027724E-01 | 8.52589E-03 | -4.291818E-04 | -3.400936E-03 | 1.629023E-03 | 1.543706E-04 |
| 4 | -1 | 7.85819E-01 | -5.977613E-01 | 2.644539E-01 | 4.285901E-01 | -8.755624E-02 | -3.518754E-01 | -7.407803E-02 |
| 5 | -1 | 3.624675E-01 | -4.462824E-01 | 4.044869E-01 | 8.187106E-02 | -4.255482E-01 | 3.2644E-01 | -1.138905E-01 |
| 6 | -1 | -7.577756E-02 | 4.075845E-01 | -4.19486E-01 | -3.787963E-02 | 6.991522E-01 | -4.382556E-01 | -6.431617E-02 |
| 8 | -1 | -1.519224E-01 | 1.415819E+00 | -7.73969E+00 | 2.767716E+01 | -6.157586E+01 | 1.203542E+02 | -3.919358E+02 |
| 9 | -1 | 3.387135E-02 | -5.282771E-02 | 1.909825E+00 | -4.023987E+00 | 1.880916E+00 | 1.080773E+00 | 1.690765E+00 |
| 10 | -1 | 8.350297E-02 | -6.337962E-01 | 2.902839E+00 | -4.563562E+00 | 2.089935E+00 | 7.648836E-01 | 9.986478E-01 |
| 11 | -1 | 4.663454E-02 | -6.76997E-01 | 2.445728E+00 | -4.164501E+00 | 2.189921E+00 | 1.028038E+00 | 1.270538E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -5.975998E-05 | -1.407886E-05 | -3.866936E-06 | -1.835094E-06 | 1.131884E-06 | -6.939696E-08 | 5.808784E-08 |
| 4 | 9.448077E-02 | 7.671916E-02 | -1.406532E-02 | 1.902902E-02 | -1.043651E-02 | -4.890632E-03 | -8.696599E-03 |
| 5 | 3.79299E-02 | -3.467486E-02 | 1.060082E-02 | -6.623064E-03 | 6.32298E-03 | 4.793065E-03 | 1.562045E-03 |
| 6 | -2.200397E-01 | 3.757396E-01 | 9.848795E-01 | -1.963793E+00 | 1.010611E+00 | -4.590771E-01 | 5.269904E-01 |
| 8 | 7.865038E+02 | 1.164389E+03 | -8.645452E+03 | 1.410403E+04 | -5.24031E+03 | 5.941697E+03 | -3.909321E+04 |
| 9 | -2.159752E+00 | -5.73775E+00 | 7.939014E+00 | -2.149209E+00 | -9.249844E-02 | -1.144137E-01 | 9.036724E-02 |
| 10 | -9.23803E-01 | -5.998119E+00 | 8.026614E+00 | -1.893462E+00 | -1.817119E-02 | -7.70464E-01 | -5.816305E-02 |
| 11 | -1.789935E+00 | -5.796278E+00 | 7.825187E+00 | -1.792557E+00 | -5.863436E-03 | -7.573736E-01 | 8.208472E-02 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 4.279327E-09 | -6.605801E-09 | -9.244114E-10 | 3.436345E-10 |
| 4 | 1.672175E-03 | 1.439893E-03 | 2.015326E-03 | -9.555031E-04 |
| 5 | -3.363745E-03 | -2.253217E-04 | -7.604448E-04 | 6.223962E-04 |
| 6 | -1.114633E+00 | 3.013455E-01 | 1.500243E+00 | -9.165478E-01 |
| 8 | 1.836772E+04 | 1.012382E+05 | -1.481062E+05 | 6.010184E+04 |
| 9 | -1.148644E+00 | 1.28134E+00 | -3.542013E-01 | -1.377516E-02 |
| 10 | -6.025709E-01 | 1.075507E+00 | -3.701229E-01 | 1.927957E-02 |
| 11 | -4.762212E-01 | 8.865069E-01 | -3.42146E-01 | 1.626847E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.89 | mm | 0.006 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
