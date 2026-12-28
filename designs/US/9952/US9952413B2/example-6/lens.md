# Wide-angle lens, 7 elements, 2.46 mm, f/2.3

- lens: US9952413B2/example-6
- source: US9952413B2
- example: Example 6, TABLE-US-00016 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.46
- f_number: 2.3
- half_field_deg: 55.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 7 elements and 8 aspheric surfaces. The focal length is 2.46 mm at f/2.3, with a half field of
55.6 degrees.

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
- Half field: 55.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.2005 | 1 | 1.816 / 46.62 | element 1 |
| 2 | 5.9754 | 1.5 | air |  |
| 3 | 7.3833 | 1 | 1.53112 / 55.3 | element 2, asphere |
| 4 | 1.8756 | 2.2606 | air | asphere |
| 5 | 8.735 | 2 | 1.85896 / 22.73 | element 3 |
| 6 | -25.2841 | 1.5787 | air |  |
| 7 | infinity | 0.274 | air | stop |
| 8 | -7.8559 | 1.0234 | 1.6336 / 23.61 | element 4, asphere |
| 9 | 27.5694 | 0.2164 | air | asphere |
| 10 | 6.7556 | 2 | 1.497 / 81.54 | element 5 |
| 11 | -4.2283 | 0.2 | air |  |
| 12 | 6.0473 | 2.5 | 1.53112 / 55.3 | element 6, asphere |
| 13 | -3.5191 | 0.2 | air | asphere |
| 14 | -3.8187 | 1.1869 | 1.6336 / 23.61 | element 7, asphere |
| 15 | -12.6788 | 2.9906 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.5305621 | -8.4646498E-04 | -2.5100297E-04 | -1.7652703E-05 | 5.3890583E-06 | 1.3767037E-06 | 1.3462629E-08 | -2.1684486E-08 |
| 4 | -0.951699026 | -8.2709511E-04 | 3.1730317E-05 | -7.4905079E-05 | -1.532274E-05 | -5.3460712E-06 | -2.3587148E-07 | -4.020299E-08 |
| 8 | 9.000009 | 2.1595875E-05 | -1.0542749E-03 | -2.1792729E-04 | 1.3512313E-04 | 4.3930471E-05 | -5.7804423E-05 | 2.9202184E-05 |
| 9 | -11.000007 | -3.2409291E-05 | 3.8794639E-04 | 1.5043462E-04 | 7.5618995E-05 | 2.0598268E-05 | 3.3399394E-05 | 1.1300927E-05 |
| 12 | -0.35824915 | -1.7408877E-04 | -1.3080292E-04 | 4.7484607E-05 | 2.7021768E-05 | 6.2329434E-06 | 1.2385005E-06 | 3.5138252E-07 |
| 13 | -1.96475665 | -1.0073427E-04 | 4.7469575E-04 | 1.2782115E-04 | -2.1140822E-05 | -7.6331465E-06 | 1.1756974E-07 | 3.5204681E-07 |
| 14 | -0.24748971 | 2.0198839E-03 | 2.8664523E-04 | 6.1269918E-05 | 1.6457645E-05 | 4.3179942E-06 | -5.3947515E-07 | -4.514075E-07 |
| 15 | -9.0493004 | 2.28922E-03 | 8.493286E-04 | 1.2650208E-04 | 8.8191634E-06 | -6.8755062E-06 | 6.1588468E-06 | 1.092628E-06 |

| surface | A10 |
|---|---|
| 3 | -1.746769E-09 |
| 4 | -1.555652E-08 |
| 8 | 1.4474383E-04 |
| 9 | 1.1233867E-05 |
| 12 | -7.669652E-09 |
| 13 | 7.4443179E-08 |
| 14 | -2.7680701E-07 |
| 15 | 8.4048687E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.46 | mm | 0.00984 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
