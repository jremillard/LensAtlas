# Miniature camera lens, 5 elements, 5.63 mm, f/3.2

- lens: US9581789B2/embodiment-6
- source: US9581789B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.63
- f_number: 3.2
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.63 mm at f/3.2, with a half field of 21.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.42 | 0.805 | 1.544 / 55.9 | element 1, asphere |
| 2 | -29.294 | 0.03 | air | asphere |
| 3 | -26.105 | 0.3 | 1.544 / 55.9 | element 2, asphere |
| 4 | 65.746 | 0.034 | air | asphere |
| 5 | infinity | 0.23 | air | stop |
| 6 | -2.06 | 0.96 | 1.65 / 21.4 | element 3, asphere |
| 7 | -3.454 | 0.03 | air | asphere |
| 8 | -11.175 | 0.18 | 1.544 / 55.9 | element 4, asphere |
| 9 | 7.375 | 1.079 | air | asphere |
| 10 | -2.624 | 0.486 | 1.535 / 55.7 | element 5, asphere |
| 11 | -13.737 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.613 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -6.5525 | 2.5908E-01 | -2.486E-01 | 2.4502E-01 | -1.9651E-01 | 9.153E-02 | -2.7692E-02 |
| 2 | -90 | -1.0176E-01 | 1.2149E-01 | -3.7443E-02 | -8.1243E-02 | 5.261E-02 | -8.6777E-03 |
| 3 | 90 | -2.2507E-02 | 1.5894E-01 | 6.1127E-01 | -2.5563E+00 | 3.5226E+00 | -1.7175E+00 |
| 4 | -90 | 9.9487E-02 | -4.6635E-02 | 1.095E+00 | -5.342E+00 | 9.2193E+00 | -6.2623E+00 |
| 6 | -11.82 | -1.7711E-01 | 1.4276E-01 | -4.0957E-01 | 7.8243E-01 | -1.33E+00 | 0 |
| 7 | -27.302 | -3.4405E-01 | 1.437E+00 | -3.6422E+00 | 4.8817E+00 | -2.4609E+00 | 0 |
| 8 | 63.204 | -1.9135E-01 | 1.1529E+00 | -2.7328E+00 | 1.709E+00 | 1.6877E+00 | -1.8135E+00 |
| 9 | -30.076 | 1.5934E-01 | 1.8628E-01 | -9.5543E-01 | 1.1924E+00 | -6.5961E-01 | 1.4384E-01 |
| 10 | -29.58 | -1.8552E-01 | 1.7365E-01 | -5.4917E-02 | 1.2614E-03 | -1.8595E-03 | 1.146E-03 |
| 11 | -75.487 | -8.2054E-02 | 1.8673E-02 | 1.4135E-02 | -9.8563E-03 | 1.8156E-03 | -1.2427E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.63 | mm | 0.0225 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.51 | mm | 0.0201 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.3 | mm | 0.274 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.78 | mm | 0.0862 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.14 | mm | 0.0651 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.16 | mm | 0.0493 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
