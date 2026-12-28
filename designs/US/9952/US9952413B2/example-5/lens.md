# Wide-angle lens, 7 elements, 2.42 mm, f/2.3

- lens: US9952413B2/example-5
- source: US9952413B2
- example: Example 5, TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.42
- f_number: 2.3
- half_field_deg: 56
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.42 mm at f/2.3, with a half field of
56 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.0622 | 1 | 1.755 / 52.32 | element 1 |
| 2 | 6.7259 | 1.5017 | air |  |
| 3 | 6.6866 | 1 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 1.8301 | 2.5 | air | asphere |
| 5 | 7.6342 | 2 | 1.85478 / 24.8 | element 3 |
| 6 | -67.5865 | 2 | air |  |
| 7 | infinity | 0.2 | air | stop |
| 8 | -6.4171 | 1 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 71.6294 | 0.2 | air | asphere |
| 10 | 7.804 | 2.0132 | 1.59522 / 67.73 | element 5 |
| 11 | -4.8544 | 0.2137 | air |  |
| 12 | 6.4774 | 2.5 | 1.53112 / 55.3 | element 6, asphere |
| 13 | -3.0735 | 0.2 | air | asphere |
| 14 | -3.3285 | 0.9 | 1.6336 / 23.61 | element 7, asphere |
| 15 | -10.6162 | 2.9836 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -7.1221226 | -9.7811799E-04 | -2.6752819E-04 | -2.4386571E-05 | 4.3274089E-06 | 1.2408224E-06 | -5.2641702E-10 | -2.2722179E-08 |
| 4 | -1.048389472 | -8.3825254E-04 | -4.7098756E-05 | -9.4237684E-06 | -8.033556E-06 | -1.9164762E-06 | -7.4247823E-08 | -2.341452E-08 |
| 8 | 7.9545563 | 7.9140289E-05 | -1.2242874E-04 | -1.0937301E-04 | 1.6152833E-04 | 6.9897384E-05 | -4.5662175E-05 | 3.6916279E-05 |
| 9 | -5.0423074 | -5.3008458E-06 | 2.3425098E-04 | 1.3827079E-04 | 7.1873014E-05 | 2.0386805E-05 | 3.3914446E-05 | 1.023758E-05 |
| 12 | -0.1632262 | -2.317203E-04 | -8.4347407E-05 | 3.6180041E-05 | 1.4005289E-05 | 3.0198551E-06 | 7.3940101E-07 | 1.6383867E-07 |
| 13 | -1.83333103 | -2.0965683E-04 | 4.9740707E-04 | 1.3595643E-04 | -1.5893855E-05 | -7.6759626E-06 | -1.2357959E-07 | 2.3641332E-07 |
| 14 | -0.69209818 | 2.0388258E-03 | 2.3139568E-04 | 5.9940472E-05 | 1.4283623E-05 | 3.8912032E-06 | -5.2717767E-07 | -2.4490944E-07 |
| 15 | -11.000009 | 1.8307524E-03 | 6.8416248E-04 | 9.049249E-05 | -6.692684E-06 | -7.9462036E-06 | 4.518042E-06 | 9.8838275E-07 |

| surface | A10 |
|---|---|
| 3 | 3.6344497E-10 |
| 4 | -4.3160397E-09 |
| 8 | 9.7413226E-05 |
| 9 | 6.9420338E-06 |
| 12 | -5.8351537E-09 |
| 13 | 3.7915926E-08 |
| 14 | -9.1118471E-08 |
| 15 | 8.1505374E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.42 | mm | 0.00968 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
