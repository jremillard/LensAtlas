# Miniature camera lens, 4 elements, 6.47 mm, f/2.8

- lens: US9753254B2/embodiment-5
- source: US9753254B2
- example: Embodiment 5, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.47
- f_number: 2.8
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 6.47 mm at f/2.8, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.495 | air | stop |
| 2 | 1.569 | 0.958 | 1.544 / 55.9 | element 1, asphere |
| 3 | -9.637 | 0.317 | air | asphere |
| 4 | -2.119 | 0.294 | 1.639 / 23.5 | element 2, asphere |
| 5 | 12.159 | 1.344 | air | asphere |
| 6 | -9.42 | 0.517 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.291 | 0.05 | air | asphere |
| 8 | -12.233 | 0.25 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.761 | 0.329 | air | asphere |
| 10 | infinity | 0.48 | 1.517 / 64.2 |  |
| 11 | infinity | 1.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1221 | 3.4627E-02 | 7.2741E-03 | 1.1113E-03 | 8.4353E-04 | 4.1656E-04 | 0 |
| 3 | -54.636 | 2.3842E-02 | 3.2213E-04 | -5.1494E-03 | 2.5889E-03 | -7.775E-04 | 0 |
| 4 | 0.44526 | 3.3839E-01 | -3.4703E-01 | 2.7769E-01 | -1.3768E-01 | 2.8331E-02 | 0 |
| 5 | 1.1238 | 3.3679E-01 | -2.4682E-01 | 1.8838E-01 | -4.1481E-02 | -5.3277E-03 | 2.961E-02 |
| 6 | 32.075 | 3.8734E-02 | -6.5284E-02 | 1.4654E-02 | -1.6744E-02 | -1.5571E-03 | 2.7566E-03 |
| 7 | -19.703 | -6.7952E-02 | -1.9927E-02 | -7.9869E-03 | 7.4456E-03 | 4.8155E-04 | -8.4651E-04 |
| 8 | -12.743 | -2.4126E-01 | 9.3749E-02 | 1.5999E-02 | -3.7951E-03 | -9.9451E-04 | -1.4319E-04 |
| 9 | -39.165 | -1.6336E-01 | 1.1366E-01 | -2.1476E-02 | -4.7862E-03 | 1.3827E-03 | 3.0361E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.47 | mm | 0.0259 | printed | TABLE-US-00010 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.56 | mm | 0.0205 | printed | TABLE-US-00010 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00010 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.12 | mm | 0.033 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
