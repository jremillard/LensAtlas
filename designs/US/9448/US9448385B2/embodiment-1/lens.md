# Miniature camera lens, 6 elements, 4.19 mm, f/2

- lens: US9448385B2/embodiment-1
- source: US9448385B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.19
- f_number: 2
- half_field_deg: 39.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.19 mm at f/2, with a half field of
39.1 degrees.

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
- Half field: 39.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.35 | air | stop |
| 2 | 1.676 | 0.604 | 1.565 / 54.5 | element 1, asphere |
| 3 | 7.221 | 0.06 | air | asphere |
| 4 | 56.882 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 6.852 | 0.454 | air | asphere |
| 6 | 13.806 | 0.351 | 1.65 / 21.4 | element 3, asphere |
| 7 | 12.43 | 0.25 | air | asphere |
| 8 | -3.703 | 0.852 | 1.565 / 54.5 | element 4, asphere |
| 9 | -1.673 | 0.05 | air | asphere |
| 10 | 2.823 | 0.32 | 1.65 / 21.4 | element 5, asphere |
| 11 | 1.907 | 0.671 | air | asphere |
| 12 | 3.398 | 0.424 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.561 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.454 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.18236 | -7.3168E-03 | 3.4749E-02 | -9.0661E-02 | 1.0269E-01 | -5.1432E-02 | 1.5926E-03 | 0 |
| 3 | 3 | -4.708E-02 | -6.5871E-02 | 2.7827E-01 | -3.5974E-01 | 1.9713E-01 | -4.2918E-02 | 0 |
| 4 | 3 | -4.5682E-02 | -2.3608E-03 | 3.0479E-01 | -4.844E-01 | 3.267E-01 | -7.5873E-02 | 0 |
| 5 | -7.9614 | 1.4728E-03 | 4.1007E-02 | 9.1522E-02 | -1.5332E-01 | 7.1663E-02 | 1.9541E-02 | 0 |
| 6 | -20 | -1.6934E-01 | 2.4013E-01 | -1.0396E+00 | 2.1704E+00 | -2.6066E+00 | 1.6238E+00 | -3.9106E-01 |
| 7 | -20 | -1.2375E-01 | 1.3285E-01 | -3.728E-01 | 5.3947E-01 | -4.5269E-01 | 2.0672E-01 | -3.6434E-02 |
| 8 | -16.564 | -3.0502E-02 | 5.2468E-02 | -3.713E-02 | 1.6045E-02 | -2.7334E-03 | 0 | 0 |
| 9 | -1.7368 | 1.251E-02 | -1.097E-02 | 2.0197E-03 | 1.8476E-02 | -1.3541E-02 | 3.6612E-03 | -3.6262E-04 |
| 10 | -1.7312 | -1.0421E-01 | 2.5362E-02 | -8.9906E-03 | 1.1884E-03 | -4.7946E-05 | 0 | 0 |
| 11 | -7.7362 | -5.1493E-02 | 2.3601E-03 | 3.8807E-03 | -3.3247E-03 | 1.1219E-03 | -1.6849E-04 | 9.5275E-06 |
| 12 | -6.2967 | -2.2509E-01 | 9.0299E-02 | -2.3754E-02 | 4.8664E-03 | -6.9413E-04 | 5.763E-05 | -2.0662E-06 |
| 13 | -6.1093 | -1.146E-01 | 4.6501E-02 | -1.6185E-02 | 4.0635E-03 | -6.2355E-04 | 5.0934E-05 | -1.6907E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.19 | mm | 0.0168 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.01 | mm | 0.0961 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -213.42 | mm | 1.71 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.69 | mm | 0.0375 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.5 | mm | 0.084 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.87 | mm | 0.047 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
