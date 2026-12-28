# Miniature camera lens, 6 elements, 6.01 mm, f/2.84

- lens: US9726858B2/embodiment-7
- source: US9726858B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: 2.84
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6.01 mm at f/2.84, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.502 | air | stop |
| 2 | 1.399 | 0.74 | 1.54 / 59.7 | element 1, asphere |
| 3 | -18.691 | 0.068 | air | asphere |
| 4 | 7.179 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.084 | 0.377 | air | asphere |
| 6 | -89.477 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.302 | 0.748 | air | asphere |
| 8 | 32.121 | 0.348 | 1.53 / 55.8 | element 4, asphere |
| 9 | -18.792 | 0.48 | air | asphere |
| 10 | -6.251 | 0.515 | 1.65 / 21.4 | element 5, asphere |
| 11 | -2.889 | 0.182 | air | asphere |
| 12 | -1.624 | 0.303 | 1.535 / 55.7 | element 6, asphere |
| 13 | -10.519 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.441 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.12424 | 1.7833E-02 | -1.6863E-02 | 4.7831E-02 | -4.6814E-02 | 2.3748E-02 | 0 |
| 3 | -71.368 | 4.2233E-03 | 1.1745E-01 | -1.9367E-01 | 1.9263E-01 | -8.2053E-02 | 0 |
| 4 | 25.745 | -1.126E-01 | 3.189E-01 | -3.4712E-01 | 3.0395E-01 | -1.7591E-01 | 0 |
| 5 | 1.2664 | -1.1306E-01 | 4.7259E-01 | -5.2266E-01 | 1.014E+00 | -6.8379E-01 | 0 |
| 6 | 90 | 8.2297E-02 | 1.3632E-01 | 4.3014E-02 | 2.6677E-02 | -1.2408E-01 | 0 |
| 7 | 17.494 | 1.0361E-01 | 1.6699E-01 | -3.1348E-01 | 4.6277E-01 | -3.3833E-01 | 0 |
| 8 | 81.769 | 1.9817E-02 | 5.2101E-03 | -1.6214E-04 | 1.5099E-03 | 0 | 0 |
| 9 | 16.376 | 6.9801E-03 | 6.7154E-03 | 3.1114E-03 | -2.2673E-04 | 0 | 0 |
| 10 | 19.446 | 2.9179E-02 | -1.248E-01 | 7.9809E-02 | -2.9983E-02 | 6.0215E-03 | 1.3508E-04 |
| 11 | -32.014 | -5.8938E-03 | -1.2779E-01 | 9.5424E-02 | -3.5913E-02 | 5.6825E-03 | -4.5709E-05 |
| 12 | -13.373 | -3.4697E-01 | 3.4664E-01 | -1.7008E-01 | 4.1232E-02 | -3.8016E-03 | 9.2328E-06 |
| 13 | -7.1541 | -2.5317E-01 | 2.5999E-01 | -1.3111E-01 | 3.6197E-02 | -5.3808E-03 | 3.4221E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.68 | mm | 0.0374 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.54 | mm | 0.0603 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.42 | mm | 0.179 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.8 | mm | 0.0624 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.63 | mm | 0.029 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
