# Miniature camera lens, 6 elements, 4.579 mm, f/1.8

- lens: US9690075B2/embodiment-3
- source: US9690075B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.579
- f_number: 1.8
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO. LTD. from the patent "Optical
image capturing system". It has 6 elements and 12 aspheric surfaces. The focal length is 4.579 mm at
f/1.8, with a half field of 40 degrees.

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
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36005 | air | stop |
| 2 | 2.30913 | 0.901951 | 1.565 / 58 | element 1, asphere |
| 3 | 6.61404 | 0.65117 | air | asphere |
| 4 | -7.00422 | 0.23 | 1.65 / 21.4 | element 2, asphere |
| 5 | 21.66077 | 0.079932 | air | asphere |
| 6 | 4.24051 | 0.530353 | 1.565 / 58 | element 3, asphere |
| 7 | 9.55033 | 0.338364 | air | asphere |
| 8 | 3.34787 | 0.36476 | 1.583 / 30.2 | element 4, asphere |
| 9 | 3.40754 | 0.344882 | air | asphere |
| 10 | 6.58791 | 0.715764 | 1.53 / 55.8 | element 5, asphere |
| 11 | -1.42353 | 0.308903 | air | asphere |
| 12 | -4.11451 | 0.381336 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.44647 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.263746 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -6.67248 | 6.70817E-02 | -2.51877E-02 | 1.07147E-02 | -2.47197E-03 | 0 | 0 |
| 3 | 3.664138 | -3.21951E-03 | -8.35557E-03 | 3.18708E-03 | -2.48168E-03 | 0 | 0 |
| 4 | 14.828409 | -1.67293E-02 | -2.58391E-02 | 1.0598E-02 | -1.20429E-03 | 0 | 0 |
| 5 | -49.999736 | -3.57695E-02 | -1.0385E-04 | 1.47975E-03 | 1.49675E-03 | 0 | 0 |
| 6 | -26.507133 | -8.05324E-03 | -1.64556E-03 | -4.60149E-04 | 1.07245E-05 | 0 | 0 |
| 7 | -50 | -2.46949E-02 | -3.89981E-04 | -4.20092E-04 | -2.02169E-04 | 0 | 0 |
| 8 | -7.9452 | -1.75019E-02 | 3.00518E-04 | -4.5046E-04 | -1.47442E-04 | 0 | 0 |
| 9 | -11.23503 | -2.69778E-02 | -6.25681E-04 | -1.59611E-05 | -2.67964E-05 | 0 | 0 |
| 10 | 0.175257 | -3.16741E-02 | -2.91947E-03 | -2.98554E-04 | 1.38788E-04 | 4.15319E-05 | -1.1139E-05 |
| 11 | -5.510902 | -4.43712E-03 | -1.15007E-03 | -1.91341E-04 | 2.53694E-05 | 1.37306E-05 | -1.36417E-06 |
| 12 | 0.64078 | -1.13742E-03 | -5.8921E-03 | 6.42119E-04 | 6.9362E-05 | -9.97836E-07 | -7.19271E-07 |
| 13 | -9.111766 | -1.48195E-02 | 5.53028E-04 | -4.42995E-05 | -1.66606E-06 | 4.52906E-08 | 1.43494E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.579 | mm | 0.0183 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.81848 | mm | 0.0465 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.0495 | mm | 0.0644 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.9875 | mm | 0.104 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 100 | mm | 0.8 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.27192 | mm | 0.0182 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.94725 | mm | 0.0156 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 40 deg | 3.913 | mm | 0.0783 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, conic constants, aspheric terms.
- **Doubtful values** `f_element2` (calculated -8.11704), `f_element4` (calculated 100.861):
  patent's element focal lengths are for its 555 nm reference wavelength, indices are d-line.
