# Miniature camera lens, 5 elements, 1.3 mm, f/1.97

- lens: US10656389B2/embodiment-6
- source: US10656389B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.3
- f_number: 1.97
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.3 mm at f/1.97, with a half field of 42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 100 | 0.335 | 1.544 / 55.9 | element 1, asphere |
| 2 | 34.344 | 0.361 | air | asphere |
| 3 | infinity | 0.016 | air | stop |
| 4 | infinity | 0.417 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.751 | 0.099 | air | asphere |
| 6 | -4.866 | 0.15 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.37 | 0.061 | air | asphere |
| 8 | -2.699 | 0.585 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.444 | 0.03 | air | asphere |
| 10 | 0.899 | 0.28 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.37 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 90 | 4.6869E-01 | -1.9587E-01 | 3.2742E-02 | 6.5576E-01 | -7.2844E-01 | 4.7604E-01 | 6.1341E-02 |
| 2 | 90 | 8.0467E-01 | 1.7901E+00 | -2.5002E+01 | 1.6504E+02 | -5.7996E+02 | 1.1454E+03 | -9.6765E+02 |
| 4 | 0 | -5.8417E-01 | 1.0316E+01 | -4.0444E+02 | 6.9581E+03 | -7.2348E+04 | 4.1046E+05 | -9.9874E+05 |
| 5 | -9.9889 | -4.0103E+00 | 3.1196E+01 | -3.6261E+02 | 3.1841E+03 | -1.8123E+04 | 5.7379E+04 | -7.7151E+04 |
| 6 | 49.857 | -3.8282E+00 | 1.8707E+01 | -1.6227E+02 | 1.1808E+03 | -4.8865E+03 | 1.1289E+04 | -1.1553E+04 |
| 7 | -26.033 | -4.3242E-01 | -1.8042E+00 | 5.2563E+00 | -2.9098E+00 | -1.4528E+00 | -3.1305E+00 | -2.0845E+00 |
| 8 | -4.6288 | 2.0056E+00 | -8.6827E+00 | 9.2005E+00 | 4.9669E+01 | -1.8589E+02 | 2.4951E+02 | -1.2891E+02 |
| 9 | -4.3003 | -2.3338E+00 | 1.1573E+01 | -4.2736E+01 | 9.51E+01 | -9.7851E+01 | 3.6333E+01 | -1.0284E+00 |
| 10 | -7.7172 | -6.668E-01 | 7.1073E-01 | -2.2707E+00 | 6.3425E+00 | -9.0693E+00 | 6.704E+00 | -2.021E+00 |
| 11 | -3.7246 | -6.671E-01 | 1.208E+00 | -2.3135E+00 | 3.2917E+00 | -2.8946E+00 | 1.3817E+00 | -2.7238E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -96.33 | mm | 0.771 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.38 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -1.66 | mm | 0.0133 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.9 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.44 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
