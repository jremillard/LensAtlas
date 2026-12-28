# Miniature camera lens, 4 elements, 2.8 mm, f/2.6

- lens: US8670189B2/embodiment-2
- source: US8670189B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.6
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.8 mm at f/2.6, with a
half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.43452 | 0.408 | 1.544 / 55.9 | element 1, asphere |
| 2 | 14.3732 | 0.04 | air | asphere |
| 3 | infinity | 0.549 | air | stop |
| 4 | -0.77435 | 0.25 | 1.634 / 23.8 | element 2, asphere |
| 5 | -1.33071 | 0.05 | air | asphere |
| 6 | 6.8315 | 0.701 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.06051 | 0.05 | air | asphere |
| 8 | 1.32263 | 0.25 | 1.634 / 23.8 | element 4, asphere |
| 9 | 0.6957 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 |  |
| 11 | infinity | 0.509 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.875137 | -3.09101E-03 | -1.01472E-01 | -2.92796E-02 | 5.07425E-02 | -1.81319E+00 | 1.77171E+00 | 0 |
| 2 | -1 | -1.30466E-01 | -1.09584E-01 | -3.80604E-01 | -5.98388E-01 | 2.50729E+00 | -1.00518E-02 | 0 |
| 4 | -0.849115 | -2.42867E-01 | 4.32416E-01 | -1.52982E+00 | 1.26593E+01 | -1.9035E+01 | 9.6469E-01 | 3.14657E+00 |
| 5 | 0.836011 | -2.87889E-01 | 5.905E-01 | 2.01908E-01 | 1.63812E-01 | 4.66664E-01 | 3.72484E-01 | -1.54695E+00 |
| 6 | -20 | -3.19578E-02 | 1.33601E-02 | -3.50339E-02 | 9.83784E-04 | 1.44711E-02 | 8.09893E-03 | -6.3657E-03 |
| 7 | -13.0563 | 1.88345E-01 | -2.43363E-01 | 7.31739E-02 | 1.91055E-02 | -1.26466E-02 | -5.84045E-03 | 3.61461E-03 |
| 8 | -3.79703 | -1.98719E-01 | 3.74569E-02 | -1.54141E-02 | -7.6081E-03 | -9.01375E-04 | 2.81641E-04 | 8.81257E-04 |
| 9 | -5.71641 | -1.27861E-01 | 1.09937E-02 | -8.98158E-03 | 2.90494E-03 | 2.19658E-04 | -1.08892E-03 | 3.16537E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.54 | mm | 0.0283 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.74 | mm | 0.0219 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
