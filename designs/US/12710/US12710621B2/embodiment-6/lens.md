# Wide-angle lens, 4 elements, 1.98 mm, f/2.42

- lens: US12710621B2/embodiment-6
- source: US12710621B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.98
- f_number: 2.42
- half_field_deg: 45.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photography optical lens assembly,
image capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.98 mm at f/2.42, with a half field of 45.3 degrees.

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
- Half field: 45.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.119 | air | stop |
| 2 | 0.7578 | 0.261 | 1.534 / 56 | element 1, asphere |
| 3 | 1.9534 | 0.064 | air | asphere |
| 4 | infinity | 0.096 | air |  |
| 5 | -4.8127 | 0.158 | 1.669 / 19.5 | element 2, asphere |
| 6 | 66.6667 | 0.12 | air | asphere |
| 7 | -1.8695 | 0.255 | 1.551 / 44.8 | element 3, asphere |
| 8 | -0.8628 | 0.242 | air | asphere |
| 9 | infinity | 0.552 | air |  |
| 10 | 4.1105 | 0.226 | 1.534 / 56 | element 4, asphere |
| 11 | 0.7691 | 0.324 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0297253 | -3.1538583E-01 | 1.49049146E+01 | -2.76162238E+02 | 2.87906423E+03 | -1.64630783E+04 | 4.40062417E+04 | -1.10932794E+04 |
| 3 | -1.42256 | -2.09245678E-01 | 1.18037005E+01 | -5.07090219E+02 | 1.0892142E+04 | -1.35958952E+05 | 9.65130977E+05 | -3.62218438E+06 |
| 5 | 6.59943 | -1.54925841E+00 | 3.18951034E+01 | -1.70421698E+03 | 5.21599552E+04 | -9.82057985E+05 | 1.16424061E+07 | -8.71651709E+07 |
| 6 | -98.7323 | -9.42501615E-01 | 1.03485009E+00 | 2.39209608E+02 | -8.42043447E+03 | 1.47001874E+05 | -1.54645355E+06 | 1.03911419E+07 |
| 7 | 2.68778 | -1.65053829E-03 | -1.46556225E+01 | 4.79969093E+02 | -8.76174966E+03 | 1.02205361E+05 | -7.76664662E+05 | 3.90054577E+06 |
| 8 | -0.881532 | -2.03154597E-01 | 3.15403904E+00 | -6.85232676E+01 | 1.23358023E+03 | -1.40532489E+04 | 1.07202812E+05 | -5.56844927E+05 |
| 10 | -28.3382 | -2.07940207E+00 | 5.01539657E+00 | -9.45149374E+00 | 1.39307748E+01 | -1.44297066E+01 | 1.01699835E+01 | -4.84001326E+00 |
| 11 | -0.996074 | -2.32113805E+00 | 6.41767747E+00 | -1.429329E+01 | 2.3595572E+01 | -2.85858718E+01 | 2.54072552E+01 | -1.65479403E+01 |

| surface | A18 | A20 | A22 | A24 | A26 | A28 |
|---|---|---|---|---|---|---|
| 2 | -1.29499699E+05 | 0 | 0 | 0 | 0 | 0 |
| 3 | 5.55323516E+06 | 0 | 0 | 0 | 0 | 0 |
| 5 | 3.99195276E+08 | -1.01874202E+09 | 1.10686793E+09 | 0 | 0 | 0 |
| 6 | -4.48959422E+07 | 1.20624155E+08 | -1.83014772E+08 | 1.19417126E+08 | 0 | 0 |
| 7 | -1.2852741E+07 | 2.66900806E+07 | -3.16104876E+07 | 1.6234811E+07 | 0 | 0 |
| 8 | 2.00712874E+06 | -5.04759272E+06 | 8.70182629E+06 | -9.78936853E+06 | 6.45645498E+06 | -1.88800853E+06 |
| 10 | 1.52753612E+00 | -3.04116571E-01 | 3.36893505E-02 | -1.34580385E-03 | -4.11161259E-05 | 0 |
| 11 | 7.85158033E+00 | -2.67420237E+00 | 6.34905974E-01 | -9.94512703E-02 | 9.20790366E-03 | -3.80407998E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.98 | mm | 0.00792 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.15 | mm | 0.0172 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.7 | mm | 0.0536 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.67 | mm | 0.0214 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -1.81 | mm | 0.0145 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
