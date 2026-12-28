# Miniature camera lens, 6 elements, 4.26 mm, f/1.69

- lens: US10627602B2/embodiment-4
- source: US10627602B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 1.69
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 4.26 mm at f/1.69, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.595 | air | stop |
| 2 | 1.646 | 0.791 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.408 | 0.077 | air | asphere |
| 4 | 2.726 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.999 | 0.361 | air | asphere |
| 6 | infinity | 0.024 | air |  |
| 7 | 7.833 | 0.469 | 1.544 / 55.9 | element 3, asphere |
| 8 | -35.879 | 0.461 | air | asphere |
| 9 | -3.882 | 0.361 | 1.639 / 23.6 | element 4, asphere |
| 10 | -3.306 | 0.05 | air | asphere |
| 11 | 2.603 | 0.375 | 1.544 / 65.9 | element 5, asphere |
| 12 | 2.693 | 0.394 | air | asphere |
| 13 | 3.739 | 0.433 | 1.639 / 23.5 | element 6, asphere |
| 14 | 1.725 | 0.35 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.453 | 1.2065E-02 | 9.129E-03 | -6.5641E-03 | 8.3551E-03 | -4.0545E-03 | 1.2528E-03 | 0 |
| 3 | -82.313 | -5.1351E-02 | 8.0844E-02 | -1.7731E-02 | -4.3349E-02 | 4.3515E-02 | -1.3391E-02 | 0 |
| 4 | -7.2239 | -2.1893E-01 | 3.0372E-01 | -1.7596E-01 | 7.2076E-03 | 4.7825E-02 | -2.0184E-02 | 0 |
| 5 | -1.1349 | -1.1369E-01 | 1.6132E-01 | -9.6441E-03 | -8.3398E-02 | 6.8072E-02 | -1.1031E-02 | 0 |
| 7 | 37.236 | -5.0142E-02 | -4.0854E-02 | 1.5758E-01 | -3.9681E-01 | 5.1644E-01 | -3.4881E-01 | 9.5941E-02 |
| 8 | 68.433 | -3.2837E-02 | -4.9693E-02 | 1.0478E-01 | -2.1323E-01 | 2.1379E-01 | -1.1271E-01 | 2.4587E-02 |
| 9 | -47.197 | -7.2612E-02 | 6.1345E-02 | -6.3448E-02 | 3.2418E-02 | -1.0193E-02 | -2.0131E-03 | 1.3532E-03 |
| 10 | -9.383 | -1.0972E-01 | 7.4429E-02 | -2.9621E-02 | 1.1844E-02 | -3.1287E-03 | 3.173E-04 | 0 |
| 11 | -1.4024 | -1.1754E-01 | -1.1538E-02 | 1.5926E-03 | 7.9934E-03 | -3.1567E-03 | 4.6339E-04 | -2.4647E-05 |
| 12 | -2.0774 | -1.4646E-02 | -6.9087E-02 | 4.778E-02 | -1.7444E-02 | 3.4958E-03 | -3.5083E-04 | 1.3677E-05 |
| 13 | -37.812 | -2.4874E-01 | 1.7077E-01 | -7.0162E-02 | 1.7402E-02 | -2.5059E-03 | 1.9355E-04 | -6.2246E-06 |
| 14 | -11.303 | -1.4157E-01 | 7.2986E-02 | -2.8555E-02 | 7.4078E-03 | -1.1518E-03 | 9.5666E-05 | -3.2325E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.39 | mm | 0.0351 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -13.01 | mm | 0.104 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.87 | mm | 0.095 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 28.05 | mm | 0.224 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 57.95 | mm | 0.464 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.47 | mm | 0.0438 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Lens 5 is printed with Abbe number 65.9 at index 1.544, probably a misprint for 55.9; the printed
  value is kept.
