# Wide-angle lens, 5 elements, 1.62 mm, f/2.4

- lens: US9696519B1/embodiment-2
- source: US9696519B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 2.4
- half_field_deg: 65
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 1.62 mm at f/2.4, with a half field of 65 degrees.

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
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.771 | 0.293 | 1.544 / 56 | element 1, asphere |
| 2 | 13.891 | 0.935 | air | asphere |
| 3 | infinity | 0.025 | air | stop |
| 4 | 3.274 | 0.739 | 1.544 / 56 | element 2, asphere |
| 5 | -1.004 | 0.035 | air | asphere |
| 6 | 4.001 | 0.25 | 1.639 / 23.5 | element 3, asphere |
| 7 | 1.446 | 0.306 | air | asphere |
| 8 | 20.092 | 0.96 | 1.544 / 56 | element 4, asphere |
| 9 | -0.876 | 0.275 | air | asphere |
| 10 | -28.409 | 0.25 | 1.66 / 20.4 | element 5, asphere |
| 11 | 1.138 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.39 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -28.974 | 4.226E-01 | -3.7664E-01 | 2.4768E-01 | -8.8064E-02 | 1.1863E-02 | 0 | 0 |
| 2 | -90 | 1.1051E+00 | -1.2315E+00 | 2.5216E+00 | -3.112E+00 | 2.7825E+00 | 0 | 0 |
| 4 | 20 | -1.4398E-01 | -4.5134E-01 | 6.3744E-01 | -4.3465E+00 | 0 | 0 | 0 |
| 5 | -1.0267 | -4.2553E-02 | -1.5018E+00 | 9.3643E+00 | -3.1953E+01 | 5.034E+01 | -3.1887E+01 | 0 |
| 6 | -3.231 | -4.8896E-01 | 4.0638E-01 | 3.9971E-01 | -3.1843E+00 | 4.0319E+00 | -1.4433E+00 | 0 |
| 7 | -1.4627 | -4.2775E-01 | 6.605E-01 | -8.236E-01 | 5.9612E-01 | -2.0891E-01 | 2.2082E-02 | 0 |
| 8 | -2.6496 | 3.6771E-02 | 2.364E-03 | -1.5848E-02 | 2.0829E-02 | -1.1957E-02 | 4.9734E-03 | -1.0457E-03 |
| 9 | -0.99633 | 4.8098E-01 | -8.4899E-01 | 1.079E+00 | -8.1088E-01 | 3.2182E-01 | -5.0021E-02 | 8.2897E-06 |
| 10 | -34.941 | 2.5978E-02 | -6.4299E-01 | 8.6518E-01 | -5.6759E-01 | 1.7882E-01 | -2.1116E-02 | 0 |
| 11 | -4.2829 | -2.5135E-01 | 1.4552E-01 | -4.9814E-02 | 7.6735E-03 | -1.8407E-04 | -8.2045E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.87 | mm | 0.023 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.69 | mm | 0.0295 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.57 | mm | 0.0126 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.65 | mm | 0.0132 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
