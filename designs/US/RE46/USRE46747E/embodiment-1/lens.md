# Miniature camera lens, 5 elements, 2.85 mm, f/2.35

- lens: USRE46747E/embodiment-1
- source: USRE46747E
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.35
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing system". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.85 mm at f/2.35, with a half field of
38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.14 | air | stop |
| 2 | 1.20344 | 0.415 | 1.544 / 55.9 | element 1, asphere |
| 3 | 4.4314 | 0.12 | air | asphere |
| 4 | 4.3333 | 0.23 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.88112 | 0.123 | air | asphere |
| 6 | -15.0821 | 0.359 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.29946 | 0.256 | air | asphere |
| 8 | -0.79583 | 0.262 | 1.64 / 23.3 | element 4, asphere |
| 9 | -0.94088 | 0.342 | air | asphere |
| 10 | 2.63413 | 0.574 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.00437 | 0.4 | air | asphere |
| 12 | infinity | 0.1 | 1.516 / 64.1 |  |
| 13 | infinity | 0.271 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.103755 | 1.24646E-02 | 2.60307E-02 | -1.3914E-02 | 1.99378E-01 | -1.10184E+00 | 8.5518E-02 | 0 |
| 3 | -59.7353 | -1.76708E-01 | 1.27409E-01 | -3.71507E-01 | -1.07462E+00 | 2.45859E-02 | -1.22676E-01 | 0 |
| 4 | -62.998 | -6.1E-01 | 6.33182E-01 | -1.67746E+00 | 9.26878E-01 | -3.52174E-02 | 7.84949E-02 | 0 |
| 5 | -16.0475 | -2.24518E-01 | 4.69619E-01 | -6.26812E-01 | 1.65426E-02 | -3.96623E-02 | 2.46417E-02 | 0 |
| 6 | 3 | -1.39865E-01 | 2.35312E-01 | 1.03273E+00 | -1.12583E+00 | -1.70242E+00 | 2.93705E+00 | -1.818E+00 |
| 7 | -2.85316 | -7.48994E-02 | 1.35837E-04 | 2.93692E-01 | 8.90463E-01 | -5.25061E-01 | 2.55746E-03 | 0 |
| 8 | -3.25701 | 1.3978E-01 | -7.34782E-01 | 1.41788E+00 | -1.25174E+00 | 1.86592E-01 | 3.94098E-01 | -4.24467E-01 |
| 9 | -0.660101 | 3.9738E-01 | -3.80411E-01 | 1.4713E-01 | 2.3886E-01 | -1.08667E-01 | -1.58481E-01 | 8.98673E-02 |
| 10 | -70 | -2.87804E-01 | 9.502E-02 | -4.76421E-02 | 1.47559E-02 | 7.14737E-03 | 4.31432E-04 | -1.42169E-03 |
| 11 | -8.28107 | -1.16665E-01 | 4.81401E-02 | -2.20238E-02 | 5.86354E-03 | -1.17427E-03 | 1.34176E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.9 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.59 | mm | 0.0207 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -27.33 | mm | 0.219 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
