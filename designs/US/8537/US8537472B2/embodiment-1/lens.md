# Miniature camera lens, 5 elements, 4.13 mm, f/2.78

- lens: US8537472B2/embodiment-1
- source: US8537472B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.13
- f_number: 2.78
- half_field_deg: 32.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.13 mm at f/2.78, with a
half field of 32.9 degrees.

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
- Half field: 32.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.5359 | 0.454 | 1.544 / 55.9 | element 1, asphere |
| 2 | -8.5382 | -0.011 | air | asphere |
| 3 | infinity | 0.742 | air | stop |
| 4 | -20.3883 | 0.246 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.6535 | 0.277 | air | asphere |
| 6 | 3.077 | 0.747 | 1.544 / 55.9 | element 3, asphere |
| 7 | 13.6832 | 0.23 | air | asphere |
| 8 | -4.3858 | 1.12 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.11525 | 0.101 | air | asphere |
| 10 | 9.0987 | 0.892 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.08206 | 0.8 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.276 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.14319 | -5.13197E-02 | -1.44451E-02 | -3.87904E-02 | 9.41286E-03 | 4.49665E-03 | -1.28919E-02 |
| 2 | -6.52543 | -2.96224E-02 | -1.89244E-02 | -7.93311E-03 | -9.92319E-03 | -8.76064E-03 | 2.17634E-02 |
| 4 | 3 | 1.10555E-02 | -3.77441E-02 | 1.50638E-02 | 2.43588E-02 | -5.09948E-02 | 2.57664E-02 |
| 5 | -5.14878 | 9.39636E-03 | -1.29684E-02 | 1.23944E-02 | -1.13876E-02 | 1.84527E-03 | 1.30879E-03 |
| 6 | -2.26567 | -4.08358E-02 | -6.50231E-03 | 1.86806E-02 | -1.48198E-02 | 2.83286E-03 | 3.20307E-04 |
| 7 | 1.05428 | -2.10164E-02 | -2.01299E-02 | 1.07679E-02 | -3.94186E-03 | 6.71628E-04 | 0 |
| 8 | 4.22021 | 2.17536E-02 | 1.30547E-02 | -2.00094E-02 | 1.4911E-02 | -4.24022E-03 | 4.32667E-04 |
| 9 | -3.19203 | -4.63561E-02 | 2.63552E-02 | -1.04527E-02 | 3.53774E-03 | -4.00915E-04 | -9.88475E-07 |
| 10 | 3 | -4.31637E-02 | -1.90767E-03 | 1.87962E-03 | -4.58132E-04 | -4.26862E-05 | 1.51465E-05 |
| 11 | -4.52937 | -3.30999E-02 | 7.20248E-03 | -1.22279E-03 | 9.3991E-05 | -4.52775E-06 | 9.91811E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.13 | mm | 0.0165 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.66 | mm | 0.0373 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.82 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.12 | mm | 0.057 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
