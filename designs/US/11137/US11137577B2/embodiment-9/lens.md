# Camera lens, 6 elements, 10.5 mm, f/2.25

- lens: US11137577B2/embodiment-9
- source: US11137577B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.25
- half_field_deg: 14.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 10.5 mm at f/2.25, with a half field of 14.1 degrees.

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
- Half field: 14.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.045 | air | stop |
| 2 | 2.894 | 2.462 | 1.545 / 56.1 | element 1, asphere |
| 3 | -142.611 | 0.362 | air | asphere |
| 4 | -5.561 | 0.25 | 1.614 / 26 | element 2, asphere |
| 5 | 3.118 | 0.051 | air | asphere |
| 6 | 2.214 | 0.721 | 1.544 / 56 | element 3, asphere |
| 7 | 12.32 | 0.614 | air | asphere |
| 8 | -7.857 | 0.25 | 1.614 / 26 | element 4, asphere |
| 9 | 4.437 | 0.068 | air | asphere |
| 10 | 5.916 | 0.659 | 1.669 / 19.4 | element 5, asphere |
| 11 | -4.429 | 0.4 | air | asphere |
| 12 | -21.022 | 0.403 | 1.834 / 37.3 | element 6, asphere |
| 13 | 8.359 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 2.763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.025609 | -1.9041E-03 | 3.5105E-04 | -2.3884E-04 | 4.4479E-05 | -3.8478E-06 | -4.4269E-07 | 6.866E-08 |
| 3 | -99 | 1.016E-02 | -1.8004E-03 | -8.2873E-03 | 5.5961E-03 | -1.5254E-03 | 1.8809E-04 | -7.6333E-06 |
| 4 | -22.347 | 1.4179E-01 | -1.5035E-01 | 6.9391E-02 | -1.4283E-02 | 5.452E-04 | 1.9885E-04 | -1.5358E-05 |
| 5 | 2.9525 | 1.2212E-01 | -7.8304E-02 | 3.3026E-02 | -8.985E-02 | 9.3118E-02 | -3.7877E-02 | 5.3735E-03 |
| 6 | 0.97712 | -3.6942E-02 | 4.4526E-02 | 4.6953E-02 | -1.6844E-01 | 1.4043E-01 | -4.9322E-02 | 6.315E-03 |
| 7 | 25.109 | 9.9143E-03 | -2.6905E-02 | 7.8462E-02 | -1.0551E-01 | 6.5783E-02 | -1.9678E-02 | 2.2517E-03 |
| 8 | 28.224 | -1.6974E-02 | 1.4903E-01 | -3.4066E-01 | 3.3271E-01 | -2.008E-01 | 6.947E-02 | -1.0241E-02 |
| 9 | -99 | -2.6126E-02 | 2.4149E-01 | -4.0385E-01 | 2.7108E-01 | -9.582E-02 | 1.8202E-02 | -1.5295E-03 |
| 10 | -11.753 | -8.8913E-02 | 2.6329E-01 | -3.1902E-01 | 2.0546E-01 | -7.1642E-02 | 1.2566E-02 | -8.3746E-04 |
| 11 | -33.524 | -5.7089E-02 | 6.5444E-02 | -8.4493E-02 | 8.2741E-02 | -3.8941E-02 | 8.1042E-03 | -5.7249E-04 |
| 12 | 10.761 | -1.2679E-01 | 3.146E-02 | -4.7101E-03 | -4.0793E-04 | 3.2177E-05 | 0 | 0 |
| 13 | -99 | -9.7464E-02 | 3.8016E-02 | -1.2039E-02 | 2.3127E-03 | -1.8467E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.24 | mm | 0.0419 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.22 | mm | 0.0258 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.58 | mm | 0.0366 | printed | TABLE-US-00032 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.88 | mm | 0.031 | printed | TABLE-US-00032 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.12 | mm | 0.057 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
