# Miniature camera lens, 5 elements, 1.29 mm, f/1.63

- lens: US9335514B2/embodiment-3
- source: US9335514B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.29
- f_number: 1.63
- half_field_deg: 42.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing device and mobile terminal". It has 5 elements and 10 aspheric surfaces. The focal length
is 1.29 mm at f/1.63, with a half field of 42.2 degrees.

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
- Half field: 42.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.267 | 0.476 | 1.639 / 23.5 | element 1, asphere |
| 2 | 7.865 | 0.309 | air | asphere |
| 3 | infinity | 0.011 | air | stop |
| 4 | -74.193 | 0.431 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.375 | 0.015 | air | asphere |
| 6 | -100 | 0.23 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.271 | 0.054 | air | asphere |
| 8 | -3.229 | 0.591 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.503 | 0.03 | air | asphere |
| 10 | 0.736 | 0.28 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.383 | 0.375 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.497 | 2.7889E-01 | -4.5636E-02 | -1.257E-01 | 6.0131E-01 | -7.2469E-01 | 3.8853E-01 | 0 |
| 2 | -51.09 | 7.0176E-01 | -6.8116E-02 | 1.1847E-01 | -1.0006E+01 | 6.7986E+01 | -9.6252E+01 | 0 |
| 4 | -57.05 | 6.5859E-02 | 1.0224E+00 | -4.3953E+01 | 3.1146E+02 | -9.8573E+02 | 0 | 0 |
| 5 | -1.2389 | -4.8622E+00 | 4.6295E+01 | -2.9477E+02 | 9.1008E+02 | -1.0769E+03 | 0 | 0 |
| 6 | 21.746 | -5.6559E+00 | 4.1843E+01 | -2.6417E+02 | 8.257E+02 | -9.1892E+02 | 0 | 0 |
| 7 | 4.5498 | -4.3452E-01 | -3.092E+00 | 6.7341E+00 | -4.8757E+00 | 0 | 0 | 0 |
| 8 | 8.228 | 1.8842E+00 | -8.2392E+00 | 8.9443E+00 | 4.8796E+01 | -1.8327E+02 | 2.4925E+02 | -1.2763E+02 |
| 9 | -4.7513 | -2.3406E+00 | 1.1805E+01 | -4.2959E+01 | 9.4217E+01 | -9.8474E+01 | 3.8351E+01 | 0 |
| 10 | -5.2763 | -5.7672E-01 | 6.7776E-01 | -2.3428E+00 | 6.296E+00 | -9.0838E+00 | 6.7223E+00 | -1.9771E+00 |
| 11 | -3.2262 | -6.3131E-01 | 1.1946E+00 | -2.3205E+00 | 3.2877E+00 | -2.8978E+00 | 1.3808E+00 | -2.6959E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.29 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 43.25 | mm | 0.346 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.57 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.02 | mm | 0.00816 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.03 | mm | 0.0162 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
