# Miniature camera lens, 4 elements, 1.324 mm, f/2.37

- lens: US10241299B2/embodiment-4
- source: US10241299B2
- example: Embodiment 4, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.324
- f_number: 2.37
- half_field_deg: 37.38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 4 elements and 8 aspheric surfaces. The focal length is 1.324 mm at
f/2.37, with a half field of 37.38 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.3825 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.826378369 | 0.242 | 1.545 / 55.96 | element 1, asphere |
| 2 | 2.059435851 | 0.047 | air | asphere |
| 3 | infinity | 0.054 | air | stop |
| 4 | 1.54316432 | 0.202 | 1.642 / 22.46 | element 2, asphere |
| 5 | 1.399177166 | 0.106 | air | asphere |
| 6 | -1.190735147 | 0.318 | 1.545 / 55.96 | element 3, asphere |
| 7 | -0.35305323 | 0.029 | air | asphere |
| 8 | 0.839506984 | 0.178 | 1.642 / 22.46 | element 4, asphere |
| 9 | 0.333323218 | 0.137 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.13 |  |
| 11 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.567331 | 1.655126E-01 | -5.824348E-01 | -1.182978E+01 | 2.172763E+02 | -1.738758E+03 | -6.889623E+01 | 3.431766E+04 |
| 2 | 19.7085 | -1.704701E+00 | -1.972977E+00 | -4.312127E+01 | 8.464405E+02 | -5.534995E+03 | -1.786065E+03 | 1.251304E+05 |
| 4 | -3.621785 | -2.312997E+00 | -6.927249E-01 | -1.072428E+02 | -8.996457E+01 | 1.529361E+04 | -1.154865E+05 | 3.273054E+05 |
| 5 | 2.839174 | -6.249596E-01 | -8.604247E+00 | 6.598151E+01 | -7.998883E+02 | 5.797895E+03 | -2.122366E+04 | 3.343841E+04 |
| 6 | -24.9783 | 2.870682E-01 | -1.986057E+00 | -2.11358E+01 | 1.115432E+03 | -7.270311E+03 | -3.285153E+03 | 1.858558E+05 |
| 7 | -1.149578 | 3.210857E+00 | -6.019237E+01 | 1.049823E+03 | -1.157197E+04 | 7.80789E+04 | -3.109808E+05 | 7.126193E+05 |
| 8 | -10.33119 | -7.386775E+00 | 6.697799E+01 | -4.248551E+02 | 1.485653E+03 | -1.508217E+03 | -8.709124E+03 | 3.811917E+04 |
| 9 | -5.062763 | -4.681364E+00 | 3.876766E+01 | -2.405526E+02 | 9.983928E+02 | -2.753831E+03 | 4.961749E+03 | -5.593459E+03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | -6.862888E+05 | 9.040614E+05 |
| 7 | -8.533113E+05 | 3.811336E+05 |
| 8 | -6.206508E+04 | 3.804853E+04 |
| 9 | 3.571264E+03 | -9.839921E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.3238 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.363 | mm | 0.0189 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -51.596 | mm | 0.413 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.81 | mm | 0.00648 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.99 | mm | 0.00792 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element4` (calculated -0.99835): printed -0.990 is at the 555 nm reference
  wavelength; the table's d-line index gives -0.998.
