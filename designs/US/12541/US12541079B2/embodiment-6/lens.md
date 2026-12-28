# Infrared lens, 3 elements, 1.11 mm, f/1.43

- lens: US12541079B2/embodiment-6
- source: US12541079B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 1.43
- half_field_deg: 30
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing unit and electronic device". It has 3 elements and 6 aspheric surfaces. The focal length
is 1.11 mm at f/1.43, with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.054 | air | stop |
| 2 | 0.8092 | 0.308 | 1.634 / 20.4 | element 1, asphere |
| 3 | -99.5025 | 0.095 | air | asphere |
| 4 | infinity | 0.237 | air |  |
| 5 | -0.2511 | 0.16 | 1.634 / 20.4 | element 2, asphere |
| 6 | -0.1443 | 0.031 | air | asphere |
| 7 | -0.2762 | 0.393 | 1.616 / 23.5 | element 3, asphere |
| 8 | -10.0771 | 0.09 | air | asphere |
| 9 | infinity | 0.15 | 1.508 / 64.2 |  |
| 10 | infinity | 0.226 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.00793 | -5.6153252E-02 | 2.619681E-01 | -5.9507483E+01 | 6.6572334E+02 | -4.1551005E+03 | 8.7439357E+03 | 0 |
| 3 | 0 | -4.2804229E-01 | -2.7678104E+01 | 5.8068729E+02 | -7.6225157E+03 | 5.4220219E+04 | -1.9709854E+05 | 2.8820087E+05 |
| 5 | -1.09647 | -1.8985906E+01 | 8.1219879E+02 | -1.7033568E+04 | 2.3906902E+05 | -2.2155486E+06 | 1.3271019E+07 | -4.9316502E+07 |
| 6 | -3.59494 | -2.0957501E+01 | 5.9376481E+02 | -1.0787438E+04 | 1.3963697E+05 | -1.2270395E+06 | 7.207765E+06 | -2.7267229E+07 |
| 7 | -16.4325 | 3.3337291E+01 | -1.0417259E+03 | 2.4895774E+04 | -4.517811E+05 | 6.0500354E+06 | -5.9293579E+07 | 4.2536234E+08 |
| 8 | 0 | 8.1122114E-01 | -2.7201675E+01 | 1.7763994E+02 | 3.720043E+03 | -9.8905418E+04 | 1.125538E+06 | -7.8892175E+06 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 1.0329518E+08 | -9.3129217E+07 | 0 | 0 | 0 | 0 | 0 |
| 6 | 6.0224901E+07 | -5.89453E+07 | 0 | 0 | 0 | 0 | 0 |
| 7 | -2.2330584E+09 | 8.5311691E+09 | -2.3374204E+10 | 4.4619894E+10 | -5.6218481E+10 | 4.1938874E+10 | -1.4006972E+10 |
| 8 | 3.7296104E+07 | -1.227289E+08 | 2.821579E+08 | -4.4469034E+08 | 4.5769338E+08 | -2.7684574E+08 | 7.4536485E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.34 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.47 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
