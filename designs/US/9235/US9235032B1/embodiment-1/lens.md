# Miniature camera lens, 6 elements, 4.44 mm, f/2.1

- lens: US9235032B1/embodiment-1
- source: US9235032B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.1
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.44 mm at f/2.1, with a half field of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.312 | air | stop |
| 2 | 2.014 | 0.543 | 1.535 / 56.3 | element 1, asphere |
| 3 | 37.095 | 0.052 | air | asphere |
| 4 | 9.11 | 0.26 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.874 | 0.476 | air | asphere |
| 6 | -231.076 | 0.697 | 1.535 / 56.3 | element 3, asphere |
| 7 | -5.446 | 0.46 | air | asphere |
| 8 | -3.324 | 0.853 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.391 | 0.07 | air | asphere |
| 10 | 5.63 | 0.361 | 1.583 / 30.2 | element 5, asphere |
| 11 | 3.003 | 0.438 | air | asphere |
| 12 | -13.351 | 0.733 | 1.535 / 55.7 | element 6, asphere |
| 13 | 2.524 | 0.56 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.144 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.9368 | 4.1179E-02 | -5.4508E-03 | 1.1242E-02 | -3.3443E-03 | 6.9696E-05 | -3.863E-04 | 0 |
| 3 | -10 | -1.1679E-02 | 3.6048E-02 | -2.0955E-02 | 7.404E-04 | -4.7596E-04 | 0 | 0 |
| 4 | 3 | -4.4564E-02 | 8.2701E-02 | -8.5929E-02 | 6.9317E-02 | -4.5271E-02 | 1.6509E-02 | -2.3444E-03 |
| 5 | -10.078 | 2.777E-02 | 3.8648E-02 | -3.461E-02 | 1.7703E-02 | 1.7266E-03 | -2.6381E-03 | 8.0491E-04 |
| 6 | 3 | -4.5648E-02 | -1.1339E-02 | -1.1417E-02 | 1.4699E-03 | -2.4351E-03 | 2.612E-13 | 0 |
| 7 | 0.80014 | -3.8164E-02 | -4.6126E-03 | -5.1216E-03 | 1.7628E-04 | 3.6443E-05 | -8.6106E-05 | 0 |
| 8 | 1.5345 | -1.6418E-02 | 2.1712E-03 | 4.7769E-03 | -6.582E-04 | -3.5452E-05 | -3.974E-06 | 0 |
| 9 | -0.68412 | 4.595E-02 | -2.3202E-02 | 1.3787E-02 | -2.5963E-03 | 1.3827E-04 | 8.8223E-07 | 0 |
| 10 | -7.1679 | -3.9282E-02 | 4.9429E-03 | -1.1426E-03 | 8.9514E-06 | -3.5075E-06 | 2.7375E-06 | 0 |
| 11 | -20.8 | 1.4997E-02 | -7.2369E-03 | 9.4842E-04 | -5.231E-05 | 1.3275E-06 | -4.0925E-08 | 0 |
| 12 | 3 | -1.3438E-02 | 1.6227E-02 | -6.2674E-03 | 1.2643E-03 | -1.4211E-04 | 8.4807E-06 | -2.1169E-07 |
| 13 | -3.0276 | -4.3903E-02 | 1.3799E-02 | -3.4336E-03 | 5.8363E-04 | -6.7588E-05 | 5.0038E-06 | -2.0845E-07 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |
| 13 | 3.6334E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.42 | mm | 0.0834 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.62 | mm | 0.093 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
