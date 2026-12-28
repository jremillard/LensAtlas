# Miniature camera lens, 6 elements, 6 mm, f/2.84

- lens: US9726858B2/embodiment-5
- source: US9726858B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.84
- half_field_deg: 21.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 6 mm at f/2.84, with a half field of 21.7 degrees.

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
- Half field: 21.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.492 | air | stop |
| 2 | 1.404 | 0.699 | 1.544 / 55.9 | element 1, asphere |
| 3 | 27.876 | 0.13 | air | asphere |
| 4 | 6.345 | 0.251 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.69 | 0.283 | air | asphere |
| 6 | 5.684 | 0.258 | 1.544 / 55.9 | element 3, asphere |
| 7 | 7.378 | 0.969 | air | asphere |
| 8 | -6.582 | 0.252 | 1.53 / 55.8 | element 4, asphere |
| 9 | -5.625 | 0.332 | air | asphere |
| 10 | -7.435 | 0.493 | 1.639 / 23.5 | element 5, asphere |
| 11 | -3.755 | 0.233 | air | asphere |
| 12 | -1.643 | 0.444 | 1.535 / 55.7 | element 6, asphere |
| 13 | -5.378 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.375 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.15024 | 1.463E-02 | -1.572E-02 | 4.7826E-02 | -4.4836E-02 | 2.2079E-02 | 0 |
| 3 | -16.404 | -1.305E-03 | 1.1545E-01 | -1.8745E-01 | 1.9734E-01 | -8.5462E-02 | -2.0381E-07 |
| 4 | 14.492 | -1.1482E-01 | 3.106E-01 | -3.5867E-01 | 3.2504E-01 | -1.7621E-01 | 0 |
| 5 | 0.56982 | -1.4235E-01 | 4.6064E-01 | -5.3633E-01 | 9.4413E-01 | -6.1113E-01 | -4.264E-04 |
| 6 | -58.935 | 6.697E-02 | 1.0747E-01 | 5.774E-02 | 7.7884E-02 | -1.2053E-01 | 0 |
| 7 | -11.845 | 9.3915E-02 | 1.83E-01 | -3.0964E-01 | 4.7705E-01 | -2.6276E-01 | -6.9105E-04 |
| 8 | -22.576 | 1.6295E-02 | 8.8372E-03 | -1.181E-03 | 8.1622E-04 | 0 | 0 |
| 9 | 7.9104 | 1.8688E-02 | 4.3719E-03 | 3.4961E-03 | -2.6288E-05 | 0 | 0 |
| 10 | 25.9 | 2.7951E-02 | -1.1655E-01 | 8.0476E-02 | -3.0142E-02 | 5.8673E-03 | -3.705E-05 |
| 11 | -4.8261 | 1.1156E-03 | -1.2706E-01 | 9.5862E-02 | -3.5747E-02 | 5.7699E-03 | -5.6938E-06 |
| 12 | -5.9433 | -3.4855E-01 | 3.4511E-01 | -1.7005E-01 | 4.138E-02 | -3.7298E-03 | 4.5157E-05 |
| 13 | -50.579 | -2.4558E-01 | 2.5839E-01 | -1.3106E-01 | 3.6249E-02 | -5.375E-03 | 3.3703E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.69 | mm | 0.0215 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.18 | mm | 0.345 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 66.87 | mm | 0.535 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.28 | mm | 0.0902 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.61 | mm | 0.0369 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
