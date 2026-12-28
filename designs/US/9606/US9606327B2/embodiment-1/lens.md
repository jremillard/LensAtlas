# Wide-angle lens, 6 elements, 1.38 mm, f/2.45

- lens: US9606327B2/embodiment-1
- source: US9606327B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.45
- half_field_deg: 57.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.38 mm at
f/2.45, with a half field of 57.7 degrees.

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
- Half field: 57.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.847 | 0.24 | 1.514 / 56.8 | element 1, asphere |
| 2 | 1.481 | 0.629 | air | asphere |
| 3 | infinity | 0.013 | air | stop |
| 4 | 3.731 | 0.22 | 1.65 / 21.5 | element 2, asphere |
| 5 | 3.737 | 0.051 | air | asphere |
| 6 | -2.993 | 0.427 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.043 | 0.035 | air | asphere |
| 8 | 1.36 | 0.741 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.855 | 0.081 | air | asphere |
| 10 | -0.58 | 0.25 | 1.639 / 23.5 | element 5, asphere |
| 11 | -1.913 | 0.411 | air | asphere |
| 12 | 1.683 | 0.358 | 1.639 / 23.5 | element 6, asphere |
| 13 | 1.637 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.176 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1 | 9.6006E-01 | -2.0471E+00 | 3.4102E+00 | -3.4988E+00 | 1.9497E+00 | -4.5815E-01 | 0 |
| 2 | -48.502 | 2.6386E+00 | -7.8023E+00 | 1.9121E+01 | -1.8369E+01 | 0 | 0 | 0 |
| 4 | -50 | -5.5614E-01 | -4.1588E+00 | 1.5111E+01 | -7.3505E+01 | 0 | 0 | 0 |
| 5 | -90 | 1.8541E-01 | -3.2258E+00 | 4.882E+00 | -3.0208E-01 | -3.2919E+01 | 0 | 0 |
| 6 | -10.304 | 7.492E-01 | -4.7732E-01 | 5.1562E+00 | -1.8503E+01 | 2.0568E+01 | 0 | 0 |
| 7 | -0.65826 | -1.24E+00 | 8.8325E+00 | -3.8482E+01 | 9.6977E+01 | -8.509E+01 | 0 | 0 |
| 8 | -37.471 | 3.6186E-01 | -8.9405E-01 | 1.3113E+00 | -6.6689E-01 | 0 | 0 | 0 |
| 9 | -0.16551 | 1.8905E+00 | -6.8344E+00 | 1.3503E+01 | -1.3341E+01 | 6.0705E+00 | 0 | 0 |
| 10 | -3.6879 | 1.7988E+00 | -7.0604E+00 | 1.3558E+01 | -1.6084E+01 | 1.1554E+01 | -3.5506E+00 | 0 |
| 11 | -1.285 | 1.0507E+00 | -1.2741E+00 | 4.1042E-01 | 4.2292E-01 | -4.4054E-01 | 1.1692E-01 | 0 |
| 12 | -90 | 5.4696E-01 | -5.0932E+00 | 1.5722E+01 | -2.8627E+01 | 3.0503E+01 | -1.736E+01 | 3.9876E+00 |
| 13 | -1 | -1.185E-01 | -7.379E-01 | 1.6876E+00 | -1.9974E+00 | 1.3321E+00 | -4.7199E-01 | 6.873E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 230.77 | mm | 1.85 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.09 | mm | 0.00872 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.41 | mm | 0.0113 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 46.04 | mm | 0.368 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
