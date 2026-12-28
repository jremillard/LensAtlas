# Wide-angle lens, 12 elements, 12.37 mm, f/2.89

- lens: US9835833B2/example-2
- source: US9835833B2
- example: Example 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 12
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.37
- f_number: 2.89
- half_field_deg: 49.41
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Wide angle lens and imaging apparatus".
It has 12 elements and 4 aspheric surfaces. The focal length is 12.37 mm at f/2.89, with a half
field of 49.41 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 49.41 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.7138 | 2.5 | 1.620411 / 60.29 | element 1 |
| 2 | 16.7473 | 9 | air |  |
| 3 | 75.105 | 2 | 1.517598 / 63.5 | element 2, asphere |
| 4 | 14.3758 | 4 | air |  |
| 5 | 56.5539 | 4 | 1.882997 / 40.76 | element 3 |
| 6 | 205.9076 | 0.4 | air |  |
| 7 | 250 | 1.5 | 1.568672 / 58.5 | element 4 |
| 8 | 17.1167 | 4.74 | air | asphere |
| 9 | 36.2716 | 8.01 | 1.903658 / 31.32 | element 5 |
| 10 | -12.6574 | 1.5 | 1.739998 / 28.3 | element 6 |
| 11 | -23440.1546 | 2 | air |  |
| 12 | infinity | 3.5 | air | stop |
| 13 | 49.999 | 2.01 | 1.834 / 37.16 | element 7 |
| 14 | 12.1258 | 7 | 1.496999 / 81.54 | element 8 |
| 15 | -37.0879 | 1 | air |  |
| 16 | 43.1376 | 7.15 | 1.603112 / 60.64 | element 9 |
| 17 | -17.587 | 4.55 | air |  |
| 18 | -23.3217 | 2.5 | 1.8061 / 40.4 | element 10, asphere |
| 19 | -27.4967 | 1.5 | air | asphere |
| 20 | -213.4988 | 1.51 | 1.805181 / 25.42 | element 11 |
| 21 | 31.2496 | 5 | 1.496999 / 81.54 | element 12 |
| 22 | -54.7325 | 12.29 | air |  |
| 23 | infinity | 1.22 | 1.516798 / 64.2 |  |
| 24 | infinity | 0.998311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0.1675564 | -4.1142818E-05 | 1.0478726E-04 | 9.604475E-07 | -7.5189384E-07 | 3.7115233E-09 | 6.89011E-09 | -2.0907708E-10 |
| 8 | -2.6708937 | -3.6877045E-05 | 1.5508029E-04 | 5.4486186E-05 | -1.4541218E-05 | -3.0191064E-06 | 2.350131E-06 | -4.736985E-07 |
| 18 | -1.10556905 | 2.3434678E-04 | -3.9829454E-06 | 5.0738342E-07 | 1.7566283E-07 | 5.7939923E-09 | -2.8249169E-09 | -8.616589E-11 |
| 19 | -2.4731264 | 2.6974211E-04 | 2.1843114E-05 | 2.764147E-06 | 9.1499598E-08 | 3.1209757E-09 | -5.1790404E-09 | 3.3446068E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -4.8208552E-11 | 4.3130175E-12 | 1.1007266E-13 | -4.3353775E-14 | 1.545715E-15 | 2.9467643E-16 | -3.0880869E-17 |
| 8 | 2.852019E-08 | 2.9193494E-09 | -6.1761937E-10 | 1.0192064E-10 | -1.5493564E-11 | 3.8468302E-14 | 3.3131538E-13 |
| 18 | -2.0892805E-11 | 5.1320819E-12 | -1.5319697E-13 | 3.7219831E-14 | -1.2304123E-15 | -1.0071454E-16 | -9.356473E-17 |
| 19 | -3.7715015E-12 | -1.2876017E-13 | 2.3549564E-13 | -6.5426596E-15 | -3.974073E-15 | 4.4818406E-16 | -1.0681782E-17 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 4.6925471E-19 | 7.325732E-20 | -4.1668229E-21 | 6.9022354E-23 |
| 8 | -4.4526422E-14 | 2.599228E-15 | -7.5026027E-17 | 1.0049307E-18 |
| 18 | 9.9399854E-18 | -5.2313268E-20 | -2.1991716E-20 | 7.2227557E-22 |
| 19 | -4.3965543E-18 | 6.6810542E-19 | -3.7607494E-20 | 7.8507871E-22 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.37 | mm | 0.0495 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
