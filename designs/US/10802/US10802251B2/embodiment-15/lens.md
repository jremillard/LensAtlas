# Camera lens, 5 elements, 10.69 mm, f/2.82

- lens: US10802251B2/embodiment-15
- source: US10802251B2
- example: Embodiment 15, TABLE-US-00042 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.69
- f_number: 2.82
- half_field_deg: 15.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.69 mm at f/2.82, with a half field of 15.1 degrees.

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
- Half field: 15.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 5.3 | 2 / 25.5 |  |
| 2 | infinity | 1.27 | air |  |
| 3 | infinity | -0.438 | air | stop |
| 4 | 3.746 | 2 | 1.545 / 56 | element 1, asphere |
| 5 | -3.795 | 0.114 | air | asphere |
| 6 | -2.459 | 1.73 | 1.584 / 28.2 | element 2, asphere |
| 7 | 11.587 | 0.05 | air | asphere |
| 8 | 3.231 | 1.22 | 1.66 / 20.4 | element 3, asphere |
| 9 | 3.2 | 0.246 | air | asphere |
| 10 | infinity | -0.004 | air |  |
| 11 | 4.741 | 0.446 | 1.66 / 20.4 | element 4, asphere |
| 12 | 29.839 | 0.529 | air | asphere |
| 13 | -15.493 | 0.37 | 1.639 / 23.3 | element 5, asphere |
| 14 | 12.856 | 1.5 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 2.714 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | 0.17159 | -2.2497E-03 | -1.5827E-03 | 9.0659E-04 | -4.1116E-04 | 8.544E-05 | -7.5997E-06 | 0 |
| 5 | -1.7781 | 2.1936E-02 | -9.1768E-03 | 3.8455E-03 | -1.251E-03 | 1.9832E-04 | -1.408E-05 | 0 |
| 6 | -1.531 | 5.4734E-02 | -2.3411E-02 | 9.7603E-03 | -2.9355E-03 | 5.0219E-04 | -4.0004E-05 | 0 |
| 7 | 35.488 | 5.3705E-02 | -5.1566E-02 | 1.9234E-02 | -1.2649E-03 | -8.3305E-04 | 1.2586E-04 | 0 |
| 8 | -0.16212 | 1.0029E-02 | -2.8115E-02 | 7.7125E-03 | 2.4667E-03 | -1.3739E-03 | 1.598E-04 | 0 |
| 9 | 0.78454 | -8.8203E-02 | 4.5889E-02 | -1.6583E-02 | 1.768E-03 | -3.1245E-04 | 3.129E-04 | 0 |
| 11 | 4.2381 | -1.0592E-01 | 6.5911E-02 | -2.4699E-02 | 3.5019E-02 | -3.9596E-02 | 1.6949E-02 | -2.4273E-03 |
| 12 | -84.098 | -5.4045E-02 | 5.7905E-02 | -4.0434E-02 | 6.463E-02 | -5.9715E-02 | 2.3317E-02 | -3.2277E-03 |
| 13 | -6.6161 | -9.594E-02 | 4.6098E-02 | -3.6503E-02 | 4.5441E-02 | -3.5591E-02 | 1.2779E-02 | -1.6687E-03 |
| 14 | 49.612 | -7.4957E-02 | 2.0969E-02 | 5.0128E-04 | -4.6583E-03 | 1.36E-03 | 1.4087E-05 | -3.6095E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.69 | mm | 0.0428 | printed | TABLE-US-00042 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.82 | mm | 0.0306 | printed | TABLE-US-00042 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.32 | mm | 0.0266 | printed | TABLE-US-00042 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.47 | mm | 0.276 | printed | TABLE-US-00042 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.48 | mm | 0.0678 | printed | TABLE-US-00042 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -10.94 | mm | 0.0875 | printed | TABLE-US-00042 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
