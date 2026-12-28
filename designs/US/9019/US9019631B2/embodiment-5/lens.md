# Miniature camera lens, 2 elements, 2.86 mm, f/2.65

- lens: US9019631B2/embodiment-5
- source: US9019631B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.86
- f_number: 2.65
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It
has 2 elements and 4 aspheric surfaces. The focal length is 2.86 mm at f/2.65, with a half field of
30.1 degrees.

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
- Half field: 30.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.081 | air | stop |
| 2 | 1.198 | 0.469 | 1.544 / 55.9 | element 1, asphere |
| 3 | 40 | 0.727 | air | asphere |
| 4 | -7.8 | 1.204 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.287 | 0.3 | air | asphere |
| 6 | infinity | 0.2 | 1.517 / 64.2 |  |
| 7 | infinity | 0.321 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.2343 | -9.1659E-02 | 1.0572E+00 | -7.6786E+00 | 2.2198E+01 | -2.6706E+01 | 0 |
| 3 | -1 | -9.3633E-02 | -1.1281E+00 | 3.3364E+00 | -6.2103E+00 | 2.4338E+00 | 0 |
| 4 | 2.2607 | -4.0286E-01 | -1.4048E+00 | 5.7029E+00 | -1.0477E+01 | -4.8128E-01 | 0 |
| 5 | 3.7183 | -2.6132E-01 | 2.1298E-01 | -1.9223E-01 | 1.2442E-01 | -5.2787E-02 | 9.6901E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.86 | mm | 0.0114 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
