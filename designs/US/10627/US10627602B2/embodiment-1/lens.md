# Miniature camera lens, 6 elements, 3.93 mm, f/2.29

- lens: US10627602B2/embodiment-1
- source: US10627602B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.93
- f_number: 2.29
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 3.93 mm at f/2.29, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.249 | air | stop |
| 2 | 1.59 | 0.451 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.05 | 0.061 | air | asphere |
| 4 | 2.31 | 0.256 | 1.66 / 20.4 | element 2, asphere |
| 5 | 1.777 | 0.372 | air | asphere |
| 6 | -75.679 | 0.679 | 1.544 / 55.9 | element 3, asphere |
| 7 | -3.354 | 0.566 | air | asphere |
| 8 | -2.478 | 0.32 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.299 | 0.05 | air | asphere |
| 10 | 3.203 | 0.351 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.905 | 0.285 | air | asphere |
| 12 | 2.762 | 0.375 | 1.695 / 19.1 | element 6, asphere |
| 13 | 1.461 | 0.35 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.429 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.36985 | 1.5518E-02 | 9.4898E-03 | -9.1838E-03 | 1.0156E-02 | -6.3988E-03 | 5.0121E-03 | 0 |
| 3 | -70.417 | -8.6924E-02 | 1.59E-01 | -1.146E-01 | 1.8076E-02 | 2.766E-02 | -2.034E-02 | 0 |
| 4 | -6.4203 | -2.2418E-01 | 3.5271E-01 | -2.6918E-01 | 7.3291E-02 | 2.7574E-02 | -1.9617E-02 | 0 |
| 5 | -0.8887 | -9.7982E-02 | 1.5253E-01 | -2.6E-02 | -6.6183E-02 | 6.531E-02 | -1.1469E-02 | 0 |
| 6 | -90 | -7.1819E-02 | 1.5708E-01 | -7.7448E-01 | 2.0361E+00 | -2.9338E+00 | 2.1937E+00 | -6.6227E-01 |
| 7 | 1.867 | -4.0208E-02 | -3.3222E-02 | 8.6355E-02 | -1.4856E-01 | 1.3931E-01 | -6.8554E-02 | 1.4863E-02 |
| 8 | -16.324 | -1.1116E-01 | 9.4946E-02 | -9.5316E-02 | 6.5315E-02 | -2.8197E-02 | 5.2948E-03 | -2.1561E-04 |
| 9 | -8.1032 | -1.4624E-01 | 1.345E-01 | -7.8816E-02 | 2.935E-02 | -5.7691E-03 | 4.6114E-04 | 0 |
| 10 | -0.66228 | -1.2502E-01 | 1.8405E-02 | -3.4235E-02 | 2.6602E-02 | -7.9202E-03 | 1.0618E-03 | -5.4542E-05 |
| 11 | -1.5063 | 1.7392E-02 | -9.8366E-02 | 6.1879E-02 | -2.1557E-02 | 4.1566E-03 | -4.0478E-04 | 1.5382E-05 |
| 12 | -2.1973 | -2.735E-01 | 1.7782E-01 | -7.2056E-02 | 1.7062E-02 | -2.3123E-03 | 1.6819E-04 | -5.0763E-06 |
| 13 | -6.9958 | -1.4318E-01 | 7.5055E-02 | -2.8229E-02 | 7.0062E-03 | -1.0588E-03 | 8.662E-05 | -2.9046E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.93 | mm | 0.0157 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14.41 | mm | 0.115 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.43 | mm | 0.0514 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 29.37 | mm | 0.235 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -98.31 | mm | 0.786 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.06 | mm | 0.0405 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
