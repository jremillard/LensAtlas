# Miniature camera lens, 3 elements, 1.98 mm, f/2.219

- lens: US9638893B2/embodiment-3
- source: US9638893B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.98
- f_number: 2.219
- half_field_deg: 41.88
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 1.98 mm at
f/2.22, with a half field of 41.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 600 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.8831 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 1.691109329 | 0.846 | 1.535 / 56.07 | element 1, asphere |
| 3 | -1.132731845 | 0.278 | air | asphere |
| 4 | -0.391595003 | 0.311 | 1.642 / 22.46 | element 2, asphere |
| 5 | -0.641741143 | 0.03 | air | asphere |
| 6 | 1.406984957 | 0.815 | 1.535 / 56.07 | element 3, asphere |
| 7 | 1.553255062 | 0.252 | air | asphere |
| 8 | infinity | 0.21 | 1.517 / 64.13 |  |
| 9 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -19.49115 | 2.503769E-01 | -1.68246E-01 | -5.745426E+00 | 1.711465E+01 | 2.558724E+01 | -3.979505E+02 | 9.232178E+02 |
| 3 | -2.320148 | -5.273542E-01 | 9.285361E-01 | -7.68935E+00 | 2.19966E+01 | 1.216111E+01 | -1.451439E+02 | 1.634916E+02 |
| 4 | -0.7413095 | 1.655925E+00 | -1.468505E+00 | 7.090514E+00 | 5.324183E+00 | -5.05023E+01 | 5.272043E+01 | 1.465224E+01 |
| 5 | -0.916754 | 4.218113E-01 | -3.857547E-01 | 2.868973E+00 | -2.28924E+00 | -1.590342E+00 | -9.558163E-01 | 3.506766E+00 |
| 6 | -0.2841731 | -6.113581E-01 | 3.316423E-01 | 1.295575E-01 | -3.944963E-01 | -1.036998E+00 | 2.5537E+00 | -1.540374E+00 |
| 7 | -5.961438 | -1.13155E-01 | 4.313548E-02 | -2.339485E-02 | -1.799633E-03 | 8.737996E-03 | -4.23308E-03 | 5.775537E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.9801 | mm | 0.00792 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.412 | mm | 0.0113 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.037 | mm | 0.0243 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.457 | mm | 0.0757 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
