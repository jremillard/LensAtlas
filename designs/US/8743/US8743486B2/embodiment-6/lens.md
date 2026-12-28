# Miniature camera lens, 3 elements, 2.7 mm, f/2.87

- lens: US8743486B2/embodiment-6
- source: US8743486B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.7
- f_number: 2.87
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing lens
system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.7 mm at f/2.87, with a
half field of 36.2 degrees.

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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.256 | 0.378 | 1.544 / 56.1 | element 1, asphere |
| 3 | 4.965 | 0.522 | air | asphere |
| 4 | 3.476 | 0.32 | 1.544 / 56.1 | element 2, asphere |
| 5 | 10.186 | 0.23 | air | asphere |
| 6 | -105.064 | 1 | 1.65 / 21.4 | element 3, asphere |
| 7 | 4.199 | 0.3 | air | asphere |
| 8 | infinity | 0.2 | 1.517 / 64.2 |  |
| 9 | infinity | 0.28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.44184 | -5.8952E-02 | 2.1439E-01 | -7.9876E-01 | -1.0205E+00 | -3.3384E+00 | 2.6328E+01 |
| 3 | 3.9177 | -4.6993E-02 | -4.9807E-01 | 1.6468E+00 | -4.8727E+00 | 1.8003E+00 | 6.5487E+00 |
| 4 | 6.1959 | -6.4678E-02 | 1.6657E-01 | -1.8297E+00 | 2.1445E+00 | 2.2366E+00 | -5.0333E+00 |
| 5 | 100 | -7.0414E-02 | -1.9994E-01 | -3.0828E-01 | 2.7142E-01 | -6.3452E-01 | 9.1165E-01 |
| 6 | 100 | -2.5585E-01 | -4.9502E-01 | 9.3445E-01 | -6.6116E-01 | -3.2966E+00 | 3.1644E+00 |
| 7 | 3.3449 | -1.3943E-01 | 6.1331E-02 | -3.6062E-02 | 5.5107E-04 | 4.6376E-03 | -9.8422E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.7 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.98 | mm | 0.0238 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.54 | mm | 0.0763 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.19 | mm | 0.0495 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
