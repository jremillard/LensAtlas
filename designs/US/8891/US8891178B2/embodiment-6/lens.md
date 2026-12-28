# Miniature camera lens, 4 elements, 6.03 mm, f/2.5

- lens: US8891178B2/embodiment-6
- source: US8891178B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.03
- f_number: 2.5
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system". It has
4 elements and 8 aspheric surfaces. The focal length is 6.03 mm at f/2.5, with a half field of 24.7
degrees.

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
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.0696 | 0.3 | 1.544 | element 1, asphere |
| 2 | 3.363 | 0.207 | air | asphere |
| 3 | infinity | 0.435 | air | stop |
| 4 | -1.11825 | 0.467 | 1.544 | element 2, asphere |
| 5 | -2.25604 | 0.07 | air | asphere |
| 6 | 1.39554 | 1.524 | 1.544 | element 3, asphere |
| 7 | -6.3988 | 0.28 | air | asphere |
| 8 | -2.47912 | 1.714 | 1.64 | element 4, asphere |
| 9 | -9.5795 | 2 | air | asphere |
| 10 | infinity | 0.4 | 1.51 |  |
| 11 | infinity | 1.567 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.25644 | 2.76923E-03 | -9.6276E-03 | -7.71492E-03 | 3.3367E-04 | 0 | 0 |
| 2 | -10 | 2.47934E-02 | -1.95494E-02 | 1.39003E-03 | -3.63123E-03 | 0 | 0 |
| 4 | -5.30569 | 3.34829E-02 | -3.76151E-02 | 3.59165E-02 | -2.64029E-02 | 1.22686E-02 | -2.95524E-03 |
| 5 | -9.71601 | -1.45729E-02 | -2.82711E-02 | 2.22065E-02 | -8.83879E-03 | 1.62802E-03 | -2.09311E-05 |
| 6 | -4.94664 | 2.27767E-02 | -8.0132E-03 | 9.6284E-04 | -9.05827E-05 | 0 | 0 |
| 7 | -1 | 2.0812E-02 | 2.93582E-03 | -2.07874E-03 | 1.0169E-04 | 0 | 0 |
| 8 | -3.33701 | 2.93802E-02 | 2.48592E-03 | -1.17663E-03 | 2.43582E-06 | 0 | 0 |
| 9 | -1 | 2.64225E-02 | 2.35092E-04 | 8.60373E-06 | -4.13669E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.76 | mm | 0.0381 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.26 | mm | 0.0181 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.77 | mm | 0.0462 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 47.53 | mm | 0.38 | printed | TABLE-US-00015 or the text next to it |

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
- No Abbe numbers are printed.
