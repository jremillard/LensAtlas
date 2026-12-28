# Miniature camera lens, 5 elements, 2.9 mm, f/2.6

- lens: US8780459B2/embodiment-9
- source: US8780459B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.9
- f_number: 2.6
- half_field_deg: 43
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Optical imaging lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 2.9 mm at f/2.6, with a half field
of 43 degrees.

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
- Half field: 43.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.713 | 0.23 | 1.53 / 55.8 | element 1, asphere |
| 2 | 2.952 | 0.038 | air | asphere |
| 3 | infinity | 0.019 | air | stop |
| 4 | 2.462 | 0.459 | 1.543 / 56.5 | element 2, asphere |
| 5 | -3.268 | 0.478 | air | asphere |
| 6 | -0.867 | 0.243 | 1.633 / 23.4 | element 3, asphere |
| 7 | -1.23 | 0.185 | air | asphere |
| 8 | -1.405 | 0.514 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.911 | 0.05 | air | asphere |
| 10 | 1.254 | 0.477 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.753 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.465 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -39.099 | 5.332E-02 | -5.8767E-01 | 6.7203E-01 | -4.1654E-01 | 7.6373E-02 | -5.9675E-02 |
| 2 | -1 | -3.6204E-01 | -2.6635E-01 | 5.2311E-01 | -1.9004E-02 | -2.5156E-01 | 1.1858E-01 |
| 4 | -1 | -2.1943E-01 | -2.6629E-01 | 2.4003E-01 | -9.5375E-01 | 9.0016E-01 | -3.3912E-01 |
| 5 | -1 | -1.5939E-01 | -3.1484E-01 | 1.9911E-01 | -7.3185E-01 | 3.8147E-01 | -1.384E-01 |
| 6 | -1.8147 | -2.4323E-01 | -9.2421E-02 | 3.5539E-02 | 6.6586E-01 | -3.5855E-01 | 0 |
| 7 | -3.4448 | 5.9776E-02 | -1.1676E-01 | 1.4246E-01 | -2.7984E-02 | -7.4004E-03 | 0 |
| 8 | -9.284 | 7.3505E-02 | -1.6206E-02 | -2.305E-01 | 2.6607E-01 | -1.2933E-01 | 7.0959E-03 |
| 9 | -2.5735 | -1.1832E-01 | 1.8923E-01 | -1.7673E-01 | 7.3415E-02 | 8.8533E-03 | -7.491E-03 |
| 10 | -6.9507 | -9.4251E-02 | 6.2417E-03 | 7.709E-03 | -1.2332E-03 | -1.7613E-04 | 3.3811E-05 |
| 11 | -3.7669 | -1.0213E-01 | 3.9678E-02 | -1.2235E-02 | 2.1624E-03 | -1.6883E-04 | 1.8718E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.9 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 47.39 | mm | 0.379 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.66 | mm | 0.0213 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.56 | mm | 0.0285 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.27 | mm | 0.0422 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
