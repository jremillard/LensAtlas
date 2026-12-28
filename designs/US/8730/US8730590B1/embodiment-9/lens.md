# Miniature camera lens, 4 elements, 2.44 mm, f/2.1

- lens: US8730590B1/embodiment-9
- source: US8730590B1
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.44
- f_number: 2.1
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 2.44 mm at f/2.1, with a half field
of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.105 | air | stop |
| 2 | 1.188 | 0.489 | 1.542 | element 1, asphere |
| 3 | 4.516 | 0.44 | air | asphere |
| 4 | -4.513 | 0.221 | 1.634 | element 2, asphere |
| 5 | -4.106 | 0.11 | air | asphere |
| 6 | -0.95 | 0.54 | 1.535 | element 3, asphere |
| 7 | -1.079 | 0.04 | air | asphere |
| 8 | 1.146 | 0.706 | 1.535 | element 4, asphere |
| 9 | 0.941 | 0.5 | air | asphere |
| 10 | infinity | 0.145 | 1.517 |  |
| 11 | infinity | 0.217 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.0368 | 1.512E-01 | 1.6886E-02 | -3.9302E-01 | 1.5001E+00 | -2.4127E+00 | 0 | 0 |
| 3 | -30 | -7.1369E-03 | -1.6314E-01 | -3.7279E-01 | 9.5526E-01 | -2.6331E+00 | 0 | 0 |
| 4 | -140.15 | -5.1455E-01 | -3.7514E-01 | -3.1255E+00 | 9.356E+00 | -9.464E+00 | 0 | 0 |
| 5 | -30 | 6.3608E-01 | -1.9824E+00 | 1.5546E+00 | -1.4649E-02 | -1.1237E-01 | 0 | 0 |
| 6 | -9.5185 | 6.5776E-01 | -6.5275E-01 | -1.5906E+00 | 3.4097E+00 | -1.7632E+00 | 0 | 0 |
| 7 | -0.04856 | 3.6287E-02 | -1.3268E-01 | 3.3465E-01 | -8.473E-02 | 6.7886E-02 | 0 | 0 |
| 8 | -8.2485 | -1.064E-01 | -4.835E-01 | 9.5147E-01 | -8.2222E-01 | 3.8646E-01 | -9.4181E-02 | 9.2567E-03 |
| 9 | -3.4669 | -1.3272E-01 | -3.1436E-02 | 1.1903E-01 | -9.8991E-02 | 4.1041E-02 | -9.0401E-03 | 8.5357E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.44 | mm | 0.00976 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 59.23 | mm | 0.474 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.35 | mm | 0.259 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 48.56 | mm | 0.388 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, Abbe numbers.
- The table prints no Abbe numbers; its last column is the focal length of each lens element.
- **Doubtful value** `f_element4` (calculated 49.0848): the printed element focal length 48.56 is
  not met (49.08 calculated); the element is weak, so the three-digit index and rounded radii shift
  it.
