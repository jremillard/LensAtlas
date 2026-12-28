# Miniature camera lens, 5 elements, 2.78 mm, f/2.1

- lens: US8913329B1/embodiment-4
- source: US8913329B1
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.78
- f_number: 2.1
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image lens assembly". It has
5 elements and 10 aspheric surfaces. The focal length is 2.78 mm at f/2.1, with a half field of 38.3
degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.384 | 0.439 | 1.544 / 55.9 | element 1, asphere |
| 2 | 16.635 | 0.03 | air | asphere |
| 3 | infinity | 0.183 | air | stop |
| 4 | -3.424 | 0.202 | 1.639 / 23.5 | element 2, asphere |
| 5 | -5.396 | 0.219 | air | asphere |
| 6 | 97.686 | 0.202 | 1.639 / 23.5 | element 3, asphere |
| 7 | 6.559 | 0.143 | air | asphere |
| 8 | -1.483 | 0.679 | 1.535 / 55.7 | element 4, asphere |
| 9 | -0.789 | 0.03 | air | asphere |
| 10 | 1.77 | 0.527 | 1.535 / 55.7 | element 5, asphere |
| 11 | 0.794 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.387 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -10.862 | 4.6184E-01 | -6.92E-01 | 8.0481E-01 | -5.4858E-01 | -1.3081E-01 | 1.5632E-01 | 0 |
| 2 | -1.8293 | -2.3618E-02 | -3.6764E-02 | -4.8884E-01 | 1.6328E+00 | -2.4191E+00 | 1.4373E+00 | 0 |
| 4 | 6.5504 | 2.9427E-02 | -1.9999E-01 | 8.0874E-01 | -1.8886E+00 | 4.5714E+00 | -3.2379E+00 | 0 |
| 5 | 20 | -1.8143E-01 | 1.183E-01 | -2.5895E-01 | -9.6994E-01 | 6.7551E+00 | -6.1205E+00 | 0 |
| 6 | 20 | -1.0294E+00 | 1.5642E+00 | -1.0138E+01 | 2.4089E+01 | -1.7071E+01 | 0 | 0 |
| 7 | -7.8574 | -2.8741E-01 | -9.8172E-01 | 6.3224E+00 | -1.8736E+01 | 3.0925E+01 | -2.637E+01 | 9.0063E+00 |
| 8 | -30 | -3.981E-01 | 1.7224E+00 | -2.443E+00 | 8.489E-01 | 1.1033E+00 | -8.5E-01 | 0 |
| 9 | -2.2551 | -4.0519E-01 | 8.6209E-01 | -1.5972E+00 | 1.9693E+00 | -1.0737E+00 | 1.9993E-01 | 0 |
| 10 | -30 | -2.8313E-01 | 2.3576E-01 | -1.729E-01 | 8.4747E-02 | -1.9849E-02 | 1.6399E-03 | 0 |
| 11 | -5.0047 | -2.3403E-01 | 1.9375E-01 | -1.2669E-01 | 4.9336E-02 | -1.0536E-02 | 9.4108E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.78 | mm | 0.0111 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -15.27 | mm | 0.122 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.01 | mm | 0.0881 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.35 | mm | 0.0188 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.31 | mm | 0.0265 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
