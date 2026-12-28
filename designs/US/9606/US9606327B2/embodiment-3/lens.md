# Wide-angle lens, 6 elements, 1.55 mm, f/2.29

- lens: US9606327B2/embodiment-3
- source: US9606327B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.55
- f_number: 2.29
- half_field_deg: 59.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.55 mm at
f/2.29, with a half field of 59.9 degrees.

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
- Half field: 59.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -107.021 | 0.238 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.209 | 0.287 | air | asphere |
| 3 | infinity | 0.006 | air | stop |
| 4 | 2.425 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.962 | 0.05 | air | asphere |
| 6 | -15.68 | 0.481 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.861 | 0.035 | air | asphere |
| 8 | 1.997 | 0.789 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.908 | 0.052 | air | asphere |
| 10 | -0.645 | 0.268 | 1.639 / 23.5 | element 5, asphere |
| 11 | -1.891 | 0.317 | air | asphere |
| 12 | 1.317 | 0.368 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.973 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.293 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -50 | 5.7783E-01 | -1.1144E+00 | 1.8973E+00 | -1.7463E+00 | 5.6591E-01 | 7.6589E-02 | 0 |
| 2 | -24.772 | 2.6199E+00 | -9.8086E+00 | 3.353E+01 | -2.3977E+01 | -6.2273E+01 | 0 | 0 |
| 4 | -43.022 | -6.0117E-01 | -1.8266E+00 | -2.0273E+00 | -7.8015E+00 | 0 | 0 | 0 |
| 5 | -42.722 | 2.2233E-01 | -5.0058E+00 | 2.0124E+01 | -5.0341E+01 | 4.3927E+01 | 0 | 0 |
| 6 | -65.636 | 3.5084E-01 | 3.1549E-02 | 3.8172E+00 | -1.2742E+01 | 1.2565E+01 | 0 | 0 |
| 7 | -1.8277 | -5.1274E-01 | 2.7517E+00 | -1.4107E+01 | 4.0183E+01 | -3.4622E+01 | 0 | 0 |
| 8 | -30.993 | 3.3391E-01 | -5.7815E-01 | 6.7678E-01 | -1.209E-01 | -1.9575E-01 | 0 | 0 |
| 9 | -0.13475 | 1.9183E+00 | -6.7169E+00 | 1.1961E+01 | -1.0209E+01 | 3.801E+00 | 0 | 0 |
| 10 | -6.4865 | 1.3786E+00 | -4.3432E+00 | 4.5193E+00 | 5.6027E-01 | -4.7488E+00 | 2.7586E+00 | 0 |
| 11 | -65.987 | 6.2922E-01 | -2.0853E-01 | -1.2896E+00 | 2.2436E+00 | -1.5595E+00 | 4.1908E-01 | 0 |
| 12 | -1.1488 | -5.7596E-01 | 3.9882E-01 | -4.8294E-01 | 5.6436E-01 | -3.1479E-01 | 7.7413E-03 | 3.7519E-02 |
| 13 | -4.6286 | -1.4289E-01 | -1.1526E-01 | 2.8707E-01 | -2.8855E-01 | 1.5861E-01 | -4.7377E-02 | 5.9462E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.55 | mm | 0.0062 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.77 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.66 | mm | 0.0133 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.27 | mm | 0.0102 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.67 | mm | 0.0134 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -10 | mm | 0.08 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
