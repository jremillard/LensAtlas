# Miniature camera lens, 5 elements, 5.09 mm, f/2.84

- lens: US9606325B2/embodiment-5
- source: US9606325B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.09
- f_number: 2.84
- half_field_deg: 24.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.09 mm at f/2.84, with a half field of 24.5 degrees.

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
- Half field: 24.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.161 | air | stop |
| 2 | 2.219 | 0.527 | 1.544 / 55.9 | element 1, asphere |
| 3 | -4.587 | 0.057 | air | asphere |
| 4 | -11.902 | 0.45 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.087 | 0.375 | air | asphere |
| 6 | -2.371 | 0.283 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.4 | 1.31 | air | asphere |
| 8 | 10.245 | 0.75 | 1.544 / 55.9 | element 4, asphere |
| 9 | 8.828 | 0.219 | air | asphere |
| 10 | 2.943 | 0.649 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.722 | 0.55 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.333 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.35589 | 8.4096E-03 | 1.4703E-02 | -3.0489E-02 | 5.786E-02 | -3.1332E-02 | 0 |
| 3 | 9.2359 | 8.9836E-02 | -1.4829E-01 | 2.5258E-01 | -1.6953E-01 | 8.6002E-03 | 0 |
| 4 | 28.553 | 3.8166E-02 | -1.6422E-01 | 3.015E-01 | -2.173E-01 | 2.9168E-03 | 0 |
| 5 | -15.271 | -2.0012E-02 | 4.4756E-02 | -1.8022E-01 | 4.7256E-01 | -3.4744E-01 | 6.0417E-03 |
| 6 | 4.6204 | 4.1789E-02 | -6.5949E-03 | 7.2862E-02 | 2.4212E-01 | -1.7851E-01 | -6.5435E-03 |
| 7 | 3.4741 | 2.7678E-02 | 7.6148E-04 | 1.0756E-02 | 1.1961E-01 | -7.6186E-02 | 0 |
| 8 | -72.365 | 1.8822E-02 | -5.4753E-02 | 1.9475E-02 | -2.1517E-03 | -1.93E-03 | 0 |
| 9 | 20.282 | 1.0352E-02 | -4.2697E-02 | 3.0125E-02 | -9.5875E-03 | 1.0875E-03 | 0 |
| 10 | -2.7657 | -1.5959E-01 | 3.0496E-02 | 1.655E-02 | -8.5021E-03 | 1.103E-03 | 0 |
| 11 | -1.0548 | -1.951E-01 | 7.815E-02 | -2.4884E-02 | 5.4494E-03 | -7.8841E-04 | 5.5097E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.09 | mm | 0.0204 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.52 | mm | 0.0442 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 146.21 | mm | 1.17 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -144.21 | mm | 1.15 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -9.38 | mm | 0.075 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated 147.933): very weak element (printed 146.21, calc
  147.93); explained by rounding of the printed radii/index.
