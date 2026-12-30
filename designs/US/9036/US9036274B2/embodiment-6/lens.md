# Miniature camera lens, 5 elements, 2.25 mm, f/2.08

- lens: US9036274B2/embodiment-6
- source: US9036274B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.25
- f_number: 2.08
- half_field_deg: 33.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.25 mm at f/2.08, with a
half field of 33.1 degrees.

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
- Half field: 33.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.138 | air | stop |
| 2 | 1.104 | 0.364 | 1.535 / 56.3 | element 1, asphere |
| 3 | 3.045 | 0.104 | air | asphere |
| 4 | 2.239 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.393 | 0.137 | air | asphere |
| 6 | -13.277 | 0.459 | 1.535 / 56.3 | element 3, asphere |
| 7 | -0.88 | 0.166 | air | asphere |
| 8 | -0.477 | 0.24 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.654 | 0.031 | air | asphere |
| 10 | 0.824 | 0.32 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.629 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.383 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.09522 | 1.6757E-02 | 5.8194E-01 | -1.7628E+00 | 3.6383E+00 | -9.2056E-01 | -3.7861E-01 | 0 |
| 3 | -76.454 | -1.7299E-01 | 1.6672E-01 | 6.9807E-01 | -5.8876E+00 | 4.3154E+00 | -4.2399E+00 | 0 |
| 4 | -36.17 | -8.9992E-01 | -3.0767E-01 | 1.557E+00 | -6.6527E+00 | -3.9434E+00 | 2.0224E+00 | 0 |
| 5 | -3.2324 | -7.7072E-01 | 3.9234E-01 | -2.7935E-01 | -1.0855E+00 | -2.2411E+00 | 5.61E+00 | 0 |
| 6 | -90 | -1.5682E-01 | -4.6353E-01 | -5.7721E-05 | 1.2118E+00 | 1.0797E+00 | -1.9151E+00 | -8.7456E-01 |
| 7 | -0.11168 | -1.8683E-01 | 4.3304E-01 | -7.846E-01 | 9.8774E-01 | 4.1051E+00 | -1.5666E+00 | 0 |
| 8 | -2.613 | -4.0075E-01 | -5.3401E-01 | 1.8219E+00 | -9.8102E-01 | 1.6827E+00 | 2.4086E+00 | -4.7366E+00 |
| 9 | -0.84914 | 6.2296E-01 | -8.3557E-01 | 3.2282E-01 | 7.1473E-01 | 1.6955E-01 | -1.8946E-01 | 1.4139E-01 |
| 10 | -7.4712 | -5.0002E-01 | 1.0264E-01 | -1.2139E-01 | 1.7179E-02 | 1.1484E-01 | 1.7433E-01 | -1.4391E-01 |
| 11 | -4.6025 | -3.4424E-01 | 1.4975E-01 | -6.5869E-02 | 7.9187E-03 | 3.9141E-03 | 6.8404E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.25 | mm | 0.009 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.04 | mm | 0.0243 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.47 | mm | 0.0518 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.74 | mm | 0.0139 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.88 | mm | 0.047 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.69 | mm | 0.0935 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -5.92861): printed -5.88, calc -5.93; table rounding
  of the strongly curved 4th element.
