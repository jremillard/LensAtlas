# Camera lens, 2 elements, 2.98 mm, f/2.87

- lens: US9019631B2/embodiment-3
- source: US9019631B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.98
- f_number: 2.87
- half_field_deg: 30.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Largan Precision Co., Ltd. from the patent "Optical lens assembly". It has 2
elements and 4 aspheric surfaces. The focal length is 2.98 mm at f/2.87, with a half field of 30.1
degrees.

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
| 1 | infinity | 0.014 | air | stop |
| 2 | 1.153 | 0.614 | 1.544 / 55.9 | element 1, asphere |
| 3 | 100 | 0.084 | air | asphere |
| 4 | infinity | 0.535 | air |  |
| 5 | -2.966 | 1.357 | 1.64 / 23.3 | element 2, asphere |
| 6 | 7.519 | 0.1 | air | asphere |
| 7 | infinity | 0.2 | 1.517 / 64.2 |  |
| 8 | infinity | 0.1 | air |  |
| 9 | infinity | 0.4 | 1.517 / 64.2 |  |
| 10 | infinity | 0.101 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.65677 | -1.8904E-02 | 9.7788E-02 | -1.1837E+00 | 2.2328E+00 | -4.2258E+00 | 0 |
| 3 | -90 | -1.4519E-01 | -5.1867E-01 | 1.2431E+00 | -5.4531E+00 | 5.1748E+00 | 0 |
| 5 | 19.379 | -4.7383E-01 | 1.9158E+00 | -1.8302E+01 | 6.2488E+01 | -8.8622E+01 | 0 |
| 6 | 25.221 | -5.763E-02 | -7.6879E-02 | 8.1519E-02 | -5.8352E-02 | 2.2279E-02 | -3.6043E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.98 | mm | 0.0119 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.14 | mm | 0.0171 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.17 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
