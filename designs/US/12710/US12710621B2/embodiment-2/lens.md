# Wide-angle lens, 4 elements, 1.78 mm, f/2.42

- lens: US12710621B2/embodiment-2
- source: US12710621B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.78
- f_number: 2.42
- half_field_deg: 48.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.78 mm at f/2.42, with a half field of 48.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.091 | air | stop |
| 2 | 0.7688 | 0.27 | 1.497 / 81.6 | element 1, asphere |
| 3 | 2.0928 | 0.063 | air | asphere |
| 4 | infinity | 0.095 | air |  |
| 5 | -2.9973 | 0.133 | 1.669 / 19.5 | element 2, asphere |
| 6 | -2.4896 | 0.098 | air | asphere |
| 7 | -1.0526 | 0.286 | 1.544 / 56 | element 3, asphere |
| 8 | -0.7017 | 0.109 | air | asphere |
| 9 | infinity | 0.419 | air |  |
| 10 | 1.2964 | 0.234 | 1.534 / 56 | element 4, asphere |
| 11 | 0.5711 | 0.486 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0340142 | -1.3901496E-01 | 8.77433518E+00 | -1.72857252E+02 | 1.54221532E+03 | -2.83731838E+02 | -1.02231427E+05 | 7.25179884E+05 |
| 3 | -1.5834 | -2.5199959E-01 | 7.7207175E+00 | -2.36097148E+02 | 3.76318253E+03 | -3.96628983E+04 | 2.63201992E+05 | -9.92158825E+05 |
| 5 | -2.34086 | -7.36003063E-01 | 2.10789014E+01 | -1.87741796E+03 | 5.82631795E+04 | -1.06104269E+06 | 1.2183213E+07 | -8.87828151E+07 |
| 6 | -91.8949 | 2.37291018E+00 | -1.22802277E+02 | 3.45094893E+03 | -6.65392755E+04 | 8.72892227E+05 | -7.85075966E+06 | 4.83692097E+07 |
| 7 | -5.93483 | 1.97721945E+00 | -3.70979791E+01 | 6.05440501E+02 | -6.54229789E+03 | 4.68963014E+04 | -2.24476097E+05 | 7.15433677E+05 |
| 8 | -1.20918 | -3.61909248E-01 | 1.86604216E+01 | -3.67505815E+02 | 4.58917423E+03 | -3.68954299E+04 | 2.00161524E+05 | -7.49696966E+05 |
| 10 | -13.274 | -9.77063528E-01 | -3.2626966E+00 | 2.80753702E+01 | -9.38649136E+01 | 1.84832249E+02 | -2.35623369E+02 | 2.02695614E+02 |
| 11 | -1.26319 | -2.03350607E+00 | 2.30222237E+00 | 6.62153827E+00 | -3.60436266E+01 | 8.10790699E+01 | -1.12101593E+02 | 1.04142731E+02 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | -1.62857264E+06 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1.60979538E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 3.96980639E+08 | -9.88534402E+08 | 1.04336237E+09 | 0 | 0 | 0 |
| 6 | -2.00280351E+08 | 5.31698449E+08 | -8.155631E+08 | 5.47956114E+08 | 0 | 0 |
| 7 | -1.48927188E+06 | 1.92864982E+06 | -1.39408773E+06 | 4.22279779E+05 | 0 | 0 |
| 8 | 1.95744964E+06 | -3.55392093E+06 | 4.40079514E+06 | -3.54647356E+06 | 1.67730083E+06 | -3.53304918E+05 |
| 10 | -1.19244682E+02 | 4.7424946E+01 | -1.22145567E+01 | 1.84089259E+00 | -1.23348881E-01 | 0 |
| 11 | -6.70403348E+01 | 3.00379895E+01 | -9.20406847E+00 | 1.84005405E+00 | -2.16284663E-01 | 1.13355533E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.78 | mm | 0.00712 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.29 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 19.88 | mm | 0.159 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.15 | mm | 0.0172 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
