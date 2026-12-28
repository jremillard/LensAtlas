# Miniature camera lens, 5 elements, 3.94 mm, f/2.45

- lens: US8736977B2/embodiment-8
- source: US8736977B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.94
- f_number: 2.45
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 3.94 mm at f/2.45, with a
half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.135 | air | stop |
| 2 | 2.11459 | 0.775 | 1.53 / 55.8 | element 1, asphere |
| 3 | -18.4705 | 0.316 | air | asphere |
| 4 | -4.0027 | 0.371 | 1.65 / 21.4 | element 2, asphere |
| 5 | -30.5064 | 0.307 | air | asphere |
| 6 | -10.5783 | 0.33 | 1.544 / 55.9 | element 3, asphere |
| 7 | -19.0476 | 0.318 | air | asphere |
| 8 | 25.2653 | 0.696 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.47572 | 0.18 | air | asphere |
| 10 | 3.5462 | 0.59 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.94953 | 0.7 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.372 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.38559 | 2.75881E-02 | -1.52247E-02 | 1.52325E-02 | -3.01233E-02 | 0 | 0 | 0 |
| 3 | 10.0078 | -3.35895E-02 | -6.83007E-02 | 1.61947E-02 | -3.89297E-02 | 0 | 0 | 0 |
| 4 | -8.97184 | -6.81388E-02 | -8.54669E-02 | -3.29511E-02 | 0 | 0 | 0 | 0 |
| 5 | 1 | 8.69627E-03 | -4.40331E-02 | -2.29306E-03 | 0 | 0 | 0 | 0 |
| 6 | 1 | -6.50242E-02 | 6.57693E-02 | -2.06067E-02 | -1.13101E-03 | 0 | 0 | 0 |
| 7 | -6.87739 | -1.38034E-01 | 5.81427E-02 | -1.77377E-02 | 8.26587E-03 | 0 | 0 | 0 |
| 8 | 1 | 2.93604E-02 | -1.10555E-01 | 8.58585E-02 | -3.89228E-02 | 7.08577E-03 | 0 | 0 |
| 9 | -6.96211 | -4.34242E-02 | 1.20176E-02 | 2.84748E-03 | -8.81469E-03 | 8.42903E-03 | -3.02904E-03 | 3.75179E-04 |
| 10 | -8.16193 | -2.05892E-01 | 6.14936E-02 | -4.08816E-03 | 8.38286E-04 | -6.44025E-04 | 8.42112E-05 | 0 |
| 11 | -4.29501 | -9.12595E-02 | 3.32866E-02 | -8.61477E-03 | 1.3286E-03 | -1.07984E-04 | 3.07078E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.94 | mm | 0.0158 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.63 | mm | 0.029 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.13 | mm | 0.057 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -44.33 | mm | 0.355 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
