# Miniature camera lens, 5 elements, 2.2 mm, f/2

- lens: US9036274B2/embodiment-8
- source: US9036274B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.2
- f_number: 2
- half_field_deg: 33.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.2 mm at f/2, with a half
field of 33.9 degrees.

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
- Half field: 33.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.133 | air | stop |
| 2 | 1.142 | 0.342 | 1.603 / 42.5 | element 1, asphere |
| 3 | 2.232 | 0.105 | air | asphere |
| 4 | 2.191 | 0.232 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.168 | 0.085 | air | asphere |
| 6 | 2.442 | 0.483 | 1.535 / 56.3 | element 3, asphere |
| 7 | -1.135 | 0.218 | air | asphere |
| 8 | -0.483 | 0.28 | 1.614 / 25.6 | element 4, asphere |
| 9 | -0.668 | 0.032 | air | asphere |
| 10 | 0.873 | 0.349 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.664 | 0.4 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20554 | 7.0555E-03 | 4.4681E-01 | -1.685E+00 | 3.6247E+00 | -1.5178E-01 | -7.2016E+00 | 0 |
| 3 | -20.109 | -9.7472E-02 | 1.4952E-02 | 5.0558E-01 | -5.2048E+00 | 2.9802E+00 | -7.196E+00 | 0 |
| 4 | -18.719 | -8.1067E-01 | 6.1061E-02 | 1.8347E+00 | -8.8175E+00 | -6.7636E-01 | 1.4339E+01 | 0 |
| 5 | -0.86176 | -7.7746E-01 | 3.4526E-01 | -1.3118E-01 | 4.1469E-01 | -1.8362E+00 | 5.6871E+00 | 0 |
| 6 | 8.5482 | -1.6269E-01 | -5.8568E-01 | -1.1846E-01 | 1.0407E+00 | 1.1692E+00 | -7.3834E-01 | -1.3951E+00 |
| 7 | -0.020535 | -3.5609E-02 | 2.485E-01 | -8.4462E-01 | 6.3342E-01 | 3.0684E+00 | -2.3998E-02 | 0 |
| 8 | -2.8049 | -3.0548E-01 | -5.4295E-01 | 1.7931E+00 | -8.4408E-01 | 1.8435E+00 | 2.4085E+00 | -5.0153E+00 |
| 9 | -0.7532 | 5.6519E-01 | -6.958E-01 | 4.4087E-01 | 6.4118E-01 | 2.6221E-02 | -4.491E-01 | 4.3316E-01 |
| 10 | -7.3875 | -5.4482E-01 | 7.7136E-02 | -1.1528E-01 | 2.8179E-02 | 1.2598E-01 | 1.931E-01 | -1.6614E-01 |
| 11 | -4.4518 | -3.2314E-01 | 1.411E-01 | -6.3576E-02 | 1.0014E-02 | 6.7136E-03 | -3.1914E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.52 | mm | 0.0122 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.45 | mm | 0.0996 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
