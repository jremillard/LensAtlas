# Miniature camera lens, 5 elements, 2.96 mm, f/2.4

- lens: US8675289B2/embodiment-6
- source: US8675289B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.96
- f_number: 2.4
- half_field_deg: 36.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.96 mm at f/2.4, with a
half field of 36.9 degrees.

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
- Half field: 36.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.52902 | 0.465 | 1.544 / 55.9 | element 1, asphere |
| 3 | -28.5714 | 0.154 | air | asphere |
| 4 | -10.2355 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.05275 | 0.097 | air | asphere |
| 6 | 7.3097 | 0.447 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.27007 | 0.377 | air | asphere |
| 8 | -0.61665 | 0.28 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.73833 | 0.225 | air | asphere |
| 10 | 1.9188 | 0.579 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.92121 | 0.5 | air | asphere |
| 12 | infinity | 0.15 | 1.517 / 64.2 |  |
| 13 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.242175 | -2.09392E-03 | 3.20986E-02 | -3.45059E-01 | 9.97665E-01 | -1.85942E+00 | 8.04918E-02 | 0 |
| 3 | -29.9984 | -1.38455E-01 | 3.0519E-02 | -4.06044E-01 | 5.86797E-02 | -1.08277E+00 | -1.27404E-01 | 0 |
| 4 | -1 | -5.3951E-01 | 7.68908E-01 | -1.47802E+00 | 6.79556E-01 | -1.09508E+00 | 7.70591E-02 | 0 |
| 5 | -27.6771 | -2.50311E-01 | 3.97501E-01 | -5.64359E-01 | -2.20395E-02 | -3.84019E-04 | 4.63797E-02 | 0 |
| 6 | -30 | -2.68877E-01 | 6.58077E-02 | 6.16206E-01 | -3.22952E-01 | -1.69352E+00 | 2.96602E+00 | -1.60161E+00 |
| 7 | 0.741673 | 7.80998E-02 | -3.38031E-02 | 1.21518E-01 | 7.269E-01 | -4.88386E-01 | 8.35793E-02 | 0 |
| 8 | -2.25439 | 1.02221E-01 | -7.43036E-01 | 1.3893E+00 | -1.19669E+00 | 1.77515E-01 | 4.12882E-01 | -3.62974E-01 |
| 9 | -0.730217 | 4.38051E-01 | -3.80411E-01 | 1.21996E-01 | 2.1847E-01 | -1.20137E-01 | -1.50584E-01 | 1.30669E-01 |
| 10 | -28.667 | -2.68267E-01 | 8.566E-02 | -5.20278E-02 | 1.19296E-02 | 4.99653E-03 | -6.10007E-04 | -1.41015E-04 |
| 11 | -7.22964 | -1.15315E-01 | 4.98727E-02 | -2.27633E-02 | 5.86166E-03 | -8.49509E-04 | 5.92286E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.96 | mm | 0.0118 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.65 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.03 | mm | 0.0162 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -35.28 | mm | 0.282 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.15 | mm | 0.0332 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
