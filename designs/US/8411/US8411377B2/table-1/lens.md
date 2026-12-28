# Miniature camera lens, 4 elements, 2.03 mm, f/2.8

- lens: US8411377B2/table-1
- source: US8411377B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.03
- f_number: 2.8
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical lens assembly for image
photographing". It has 4 elements and 8 aspheric surfaces. The focal length is 2.03 mm at f/2.8,
with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.20482 | 0.316 | 1.544 / 55.9 | element 1, asphere |
| 2 | -7.7012 | 0.03 | air | asphere |
| 3 | infinity | 0.406 | air | stop |
| 4 | -3.0991 | 0.395 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.69968 | 0.062 | air | asphere |
| 6 | -0.99811 | 0.579 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.65071 | 0.04 | air | asphere |
| 8 | 1.51931 | 0.505 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.62124 | 0.4 | air | asphere |
| 10 | infinity | 0.2 | 1.517 / 64.2 |  |
| 11 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -41.7195 | 3.30286E-01 | -1.53066E+00 | 3.325E+00 | -1.15603E+01 | 3.45202E+01 | -4.94033E+01 |
| 2 | 4.95425 | -1.38321E-01 | -8.76915E-01 | 1.30514E-01 | 2.69221E+01 | -9.50759E+01 | -5.08215E+01 |
| 4 | -1 | -6.55216E-01 | 1.00267E+00 | -1.53705E+00 | -3.62084E+01 | 1.96119E+02 | -3.61807E+02 |
| 5 | 4.00157 | 1.8401E-01 | -9.96274E-01 | 3.15867E+00 | 2.66215E+00 | -1.67218E+01 | 9.4759E+00 |
| 6 | -13.0027 | -5.45182E-01 | 3.63034E+00 | -1.74375E+01 | 5.11838E+01 | -7.57263E+01 | 4.10274E+01 |
| 7 | -4.12575 | -8.1996E-01 | 1.97197E+00 | -4.06373E+00 | 3.98247E+00 | -1.27573E+00 | -2.04057E-02 |
| 8 | -0.22045 | -6.1343E-01 | 2.02104E-01 | -8.11099E-02 | -2.86991E-02 | 1.31998E-01 | -6.89114E-02 |
| 9 | -4.00694 | -2.79288E-01 | 2.26332E-01 | -1.38354E-01 | 5.05528E-02 | -9.50226E-03 | 5.73526E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.03 | mm | 0.00812 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.19 | mm | 0.0255 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.29 | mm | 0.0503 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.16 | mm | 0.0173 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.12 | mm | 0.017 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
