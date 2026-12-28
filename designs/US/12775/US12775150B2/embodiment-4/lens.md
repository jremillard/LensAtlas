# Wide-angle lens, 6 elements, 1.95 mm, f/2.38

- lens: US12775150B2/embodiment-4
- source: US12775150B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.95
- f_number: 2.38
- half_field_deg: 71.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces.
The focal length is 1.95 mm at f/2.38, with a half field of 71.5 degrees.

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
- Half field: 71.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.5949 | 0.6 | 1.729 / 54.7 | element 1 |
| 2 | 2 | 1.375 | air |  |
| 3 | -2.6925 | 0.722 | 1.545 / 56.1 | element 2, asphere |
| 4 | -1.2329 | 0.03 | air | asphere |
| 5 | 1.626 | 0.424 | 1.66 / 20.4 | element 3, asphere |
| 6 | 1.1208 | 0.218 | air | asphere |
| 7 | infinity | -0.035 | air | stop |
| 8 | 2.5099 | 0.839 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.3961 | 0.079 | air | asphere |
| 10 | -10.4773 | 0.32 | 1.669 / 19.5 | element 5, asphere |
| 11 | 3.6337 | 0.497 | air | asphere |
| 12 | infinity | 0.09 | air |  |
| 13 | 4.4128 | 0.738 | 1.534 / 56 | element 6, asphere |
| 14 | 2.6848 | 0.4 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.395 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -2.58762 | -6.02354E-02 | 8.07719E-02 | -5.66666E-02 | 2.29405E-02 | -5.10604E-03 | 4.98524E-04 | 0 |
| 4 | -6.3218 | -4.62861E-02 | 4.7413E-02 | -3.8973E-02 | 2.13284E-02 | -6.79943E-03 | 9.82873E-04 | 0 |
| 5 | -4.39629 | 1.05061E-01 | 9.19416E-02 | -4.71651E-01 | 5.87423E-01 | -4.67744E-01 | 1.84147E-01 | 0 |
| 6 | -5.19676 | -1.37346E-01 | 1.32673E+00 | -5.78951E+00 | 1.74816E+01 | -3.0909E+01 | 2.41506E+01 | 0 |
| 8 | 0.397268 | -5.63933E-02 | 9.99465E-02 | 6.35819E-01 | -3.84917E+00 | 7.05737E+00 | -4.02917E+00 | 0 |
| 9 | -0.0864579 | -3.51121E-01 | 1.78302E+00 | -5.95686E+00 | 1.1188E+01 | -1.18008E+01 | 5.44081E+00 | 0 |
| 10 | 14.1523 | -7.22801E-01 | 2.97137E+00 | -1.10395E+01 | 2.69204E+01 | -4.25327E+01 | 3.75577E+01 | -1.36428E+01 |
| 11 | -90 | -1.51104E-01 | 5.12606E-01 | -9.34445E-01 | 1.1284E+00 | -8.87367E-01 | 4.37376E-01 | -1.01885E-01 |
| 13 | 2.22598 | -2.60051E-01 | 2.24123E-01 | -1.96188E-01 | 1.85613E-01 | -1.34025E-01 | 6.42342E-02 | -1.94138E-02 |
| 14 | 0.231372 | -2.0265E-01 | 1.15132E-01 | -7.11136E-02 | 3.50582E-02 | -1.22869E-02 | 2.89702E-03 | -4.30591E-04 |

| surface | A18 | A20 |
|---|---|---|
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 13 | 3.37588E-03 | -2.58184E-04 |
| 14 | 3.40363E-05 | -8.79791E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.95 | mm | 0.0078 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.34 | mm | 0.0267 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.55 | mm | 0.0284 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.2 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.78 | mm | 0.0142 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -15.07 | mm | 0.121 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
