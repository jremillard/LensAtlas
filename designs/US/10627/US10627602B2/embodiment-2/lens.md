# Miniature camera lens, 6 elements, 4.18 mm, f/1.69

- lens: US10627602B2/embodiment-2
- source: US10627602B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 1.69
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing apparatus and electronic device". It has 6 elements and 12 aspheric
surfaces. The focal length is 4.18 mm at f/1.69, with a half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.608 | air | stop |
| 2 | 1.609 | 0.734 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.091 | 0.049 | air | asphere |
| 4 | 2.622 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 2.1 | 0.361 | air | asphere |
| 6 | infinity | 0.068 | air |  |
| 7 | 14.667 | 0.625 | 1.544 / 55.9 | element 3, asphere |
| 8 | -24.18 | 0.384 | air | asphere |
| 9 | -3.287 | 0.323 | 1.639 / 23.5 | element 4, asphere |
| 10 | -3.241 | 0.05 | air | asphere |
| 11 | 2.604 | 0.478 | 1.544 / 55.9 | element 5, asphere |
| 12 | 3.93 | 0.352 | air | asphere |
| 13 | 4.062 | 0.363 | 1.639 / 23.5 | element 6, asphere |
| 14 | 1.624 | 0.35 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.32548 | 8.7418E-03 | 2.2909E-02 | -3.6775E-02 | 4.7047E-02 | -2.8494E-02 | 7.8109E-03 | 0 |
| 3 | -85.733 | -1.1118E-01 | 1.9563E-01 | -1.1493E-01 | -2.0338E-02 | 5.9187E-02 | -2.0878E-02 | 0 |
| 4 | -10.494 | -2.5572E-01 | 4.2286E-01 | -3.3258E-01 | 1.0732E-01 | 2.0958E-02 | -1.8952E-02 | 0 |
| 5 | -0.91061 | -9.9412E-02 | 1.4248E-01 | -1.4425E-02 | -4.5815E-02 | 2.11E-02 | 1.0007E-02 | 0 |
| 7 | 68.664 | -5.5929E-02 | 5.7066E-02 | -2.6286E-01 | 5.9726E-01 | -7.9152E-01 | 5.5153E-01 | -1.589E-01 |
| 8 | -29.462 | -2.1595E-02 | -3.9179E-02 | 2.8495E-02 | -4.5703E-02 | 3.313E-02 | -1.4274E-02 | 3.2197E-03 |
| 9 | -13.01 | 3.1887E-02 | -5.9307E-02 | 2.0039E-02 | 2.9053E-03 | -9.2314E-03 | -1.143E-04 | 1.1347E-03 |
| 10 | -16.357 | -1.2585E-01 | 7.7446E-02 | -2.5652E-02 | 9.1326E-03 | -2.4361E-03 | 2.5444E-04 | 0 |
| 11 | -1.6471 | -1.3597E-01 | -4.3255E-03 | -1.8173E-03 | 1.1002E-02 | -4.2289E-03 | 6.1802E-04 | -3.243E-05 |
| 12 | -0.62649 | 2.7189E-02 | -1.1121E-01 | 7.3519E-02 | -2.7728E-02 | 5.9138E-03 | -6.4314E-04 | 2.7497E-05 |
| 13 | -75.199 | -2.419E-01 | 1.7447E-01 | -7.5364E-02 | 1.9181E-02 | -2.7734E-03 | 2.1183E-04 | -6.6741E-06 |
| 14 | -12.574 | -1.394E-01 | 7.4888E-02 | -2.9357E-02 | 7.5665E-03 | -1.181E-03 | 9.9086E-05 | -3.3825E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.42 | mm | 0.0354 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.41 | mm | 0.155 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 16.89 | mm | 0.135 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 97.28 | mm | 0.778 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 12.59 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
