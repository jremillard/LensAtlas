# Miniature camera lens, 5 elements, 3.61 mm, f/2.35

- lens: US11487089B2/embodiment-1
- source: US11487089B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.61
- f_number: 2.35
- half_field_deg: 41.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
assembly including five lenses of +−++− or +−−+− refractive powers, imaging apparatus and electronic
device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.61 mm at f/2.35, with a
half field of 41.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.113 | air | stop |
| 2 | 2.326 | 0.909 | 1.542 / 62.9 | element 1, asphere |
| 3 | -12.854 | 0.084 | air | asphere |
| 4 | infinity | -0.022 | air |  |
| 5 | 5.024 | 0.222 | 1.701 / 14.9 | element 2, asphere |
| 6 | 2.727 | 0.295 | air | asphere |
| 7 | 3.382 | 0.298 | 1.614 / 26 | element 3, asphere |
| 8 | 3.424 | 0.427 | air | asphere |
| 9 | 6.129 | 0.441 | 1.566 / 37.4 | element 4, asphere |
| 10 | -2.763 | 0.513 | air | asphere |
| 11 | 3.781 | 0.383 | 1.544 / 56 | element 5, asphere |
| 12 | 1.005 | 0.5 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.5802 | 1.9464E-02 | 3.3557E-01 | -2.5056E+00 | 8.789E+00 | -1.7197E+01 | 1.7692E+01 | -7.4628E+00 |
| 3 | 60.162 | -3.0576E-01 | 1.0606E+00 | -3.1928E+00 | 6.1359E+00 | -6.6175E+00 | 3.5621E+00 | -7.208E-01 |
| 5 | 7.4022 | -3.4349E-01 | 1.3992E+00 | -3.6989E+00 | 5.9511E+00 | -4.9145E+00 | 1.5977E+00 | 0 |
| 6 | -12.71 | -1.619E-01 | 9.3551E-01 | -2.3029E+00 | 3.1579E+00 | -2.1658E+00 | 5.8602E-01 | 0 |
| 7 | -10.75 | -3.8971E-01 | 4.7039E-01 | 3.5867E-02 | -2.7951E+00 | 8.6126E+00 | -1.4018E+01 | 1.2692E+01 |
| 8 | -17.856 | -3.3521E-01 | 3.1233E-01 | -8.1134E-01 | 2.9346E+00 | -7.1546E+00 | 1.0449E+01 | -8.9965E+00 |
| 9 | -7.2806 | 1.3585E-01 | -3.9368E-01 | 7.2044E-01 | -9.4139E-01 | 7.8306E-01 | -4.139E-01 | 1.2951E-01 |
| 10 | -0.37024 | 2.2864E-01 | -2.1366E-01 | 2.4935E-01 | -2.3775E-01 | 1.34E-01 | -4.4345E-02 | 8.625E-03 |
| 11 | -3.8329 | -4.4141E-01 | 3.8035E-01 | -2.8354E-01 | 1.5837E-01 | -5.7637E-02 | 1.3266E-02 | -1.8757E-03 |
| 12 | -5.2893 | -1.9315E-01 | 1.5566E-01 | -9.8917E-02 | 4.4403E-02 | -1.384E-02 | 2.9045E-03 | -3.8881E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | -5.7438E+00 | 9.7234E-01 |
| 8 | 4.2319E+00 | -8.2982E-01 |
| 9 | -2.0807E-02 | 1.2415E-03 |
| 10 | -9.2089E-04 | 4.172E-05 |
| 11 | 1.495E-04 | -5.1624E-06 |
| 12 | 2.9808E-05 | -9.8943E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.61 | mm | 0.0144 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.86 | mm | 0.0709 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 121.2 | mm | 0.97 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.43 | mm | 0.0274 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
