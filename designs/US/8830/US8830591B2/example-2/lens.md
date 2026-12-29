# Miniature camera lens, 4 elements, 1 mm, f/2

- lens: US8830591B2/example-2
- source: US8830591B2
- example: Example 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Projection lens and projection
display apparatus". It has 4 elements and 7 aspheric surfaces. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 103.282 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.5002 | 0.1017 | 1.48999 / 65.4 | element 1, asphere |
| 2 | 0.6501 | 0.1856 | air | asphere |
| 3 | 0.645 | 0.4622 | 1.58499 / 42.7 | element 2, asphere |
| 4 | -1.1337 | 0.7268 | air | asphere |
| 5 | -1.2103 | 0.4066 | 1.58501 / 61.7 | element 3, asphere |
| 6 | -0.6938 | 0.2033 | air | asphere |
| 7 | infinity | 1.2199 | 1.51633 / 64.1 |  |
| 8 | infinity | 0.2033 | air |  |
| 9 | 1.4352 | 0.4066 | 1.53114 / 55.4 | element 4, asphere |
| 10 | infinity | 0.0407 | air |  |
| 11 | infinity | 0.1423 | 1.52308 / 58.6 |  |
| 12 | infinity | 0.023426 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 2.4957E-01 | 1.6887E+00 | -1.2878E+00 | -1.8151E+00 | 9.4783E-01 | 2.1117E+00 | -5.0946E-02 |
| 2 | -1 | 2.0957E-01 | -3.0678E+00 | 4.1994E+00 | 3.2259E+00 | -3.9937E+00 | -6.7287E+00 | -1.8703E+00 |
| 3 | -1 | -5.6557E-02 | -1.4619E+00 | 5.4421E-01 | 1.1264E+00 | 9.0197E-01 | 1.9702E+00 | -1.2215E+00 |
| 4 | -1 | -7.8101E-03 | 4.2878E-01 | -1.1464E+00 | 3.3039E-01 | 1.4712E+00 | 1.8975E+00 | -2.2158E+00 |
| 5 | -1 | 4.176E-02 | -7.4818E-01 | 1.8359E+00 | -2.0487E+00 | -7.1308E+00 | 7.3426E+00 | 1.0884E+01 |
| 6 | -1 | -3.7197E-02 | 2.3991E-01 | -2.384E+00 | 6.3149E+00 | -3.5279E+00 | -1.3806E+01 | 2.581E+00 |
| 9 | -7.1085 | 0 | 3.2681E-01 | 0 | 0 | 0 | 0 | 0 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 1 | -3.2849E+00 | -4.8054E-02 | 1.2111E+00 | 5.067E+00 | 2.9455E+00 | 1.3243E+00 | -5.3128E+00 |
| 2 | 4.8003E+00 | 7.2294E+00 | 4.0116E+00 | -1.0317E+00 | -3.9868E+00 | -4.7846E+00 | -3.2158E+00 |
| 3 | -4.5505E+00 | -1.5035E+00 | -1.3233E+00 | 2.9995E-01 | 2.9016E+00 | 3.3612E+00 | 3.1478E+00 |
| 4 | -2.7734E+00 | 1.7514E+00 | 1.276E+00 | -2.3061E-01 | -2.4312E+00 | -4.8961E+00 | -4.4513E+00 |
| 5 | 5.6818E+00 | 5.7097E+00 | -3.1417E+00 | -1.1098E+01 | -1.6121E+01 | -1.7387E+01 | -1.4709E+01 |
| 6 | 2.07E+01 | 2.0803E+01 | 1.2138E+01 | -3.7655E+00 | -2.1168E+01 | -3.4137E+01 | -3.8346E+01 |
| 9 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 1 | -1.4544E+01 | -1.1459E+01 | -5.4951E+00 | 3.7943E+01 |
| 2 | -6.072E-01 | 3.43E+00 | -2.6639E+00 | 5.2699E+00 |
| 3 | -2.1467E+00 | -1.0136E+01 | -1.2731E+01 | 2.4133E+01 |
| 4 | -1.8596E+00 | 3.9824E+00 | 9.8542E+00 | 1.0812E+01 |
| 5 | -7.5574E+00 | 3.7151E+00 | 1.7189E+01 | 4.5828E+01 |
| 6 | -3.0539E+01 | -8.4494E+00 | 2.936E+01 | 8.7607E+01 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 0.56 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
