# Miniature camera lens, 5 elements, 5.08 mm, f/2.84

- lens: US9606325B2/embodiment-4
- source: US9606325B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.08
- f_number: 2.84
- half_field_deg: 23.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.08 mm at f/2.84, with a half field of 23.7 degrees.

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
- Half field: 23.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.169 | air | stop |
| 2 | 1.958 | 0.559 | 1.544 / 55.9 | element 1, asphere |
| 3 | -5.17 | 0.038 | air | asphere |
| 4 | -11.737 | 0.45 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.076 | 0.398 | air | asphere |
| 6 | -2.292 | 0.24 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.994 | 1.239 | air | asphere |
| 8 | 9.719 | 0.75 | 1.544 / 55.9 | element 4, asphere |
| 9 | 9.273 | 0.179 | air | asphere |
| 10 | 2.332 | 0.75 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.616 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.297 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.24749 | 1.0695E-02 | 1.4756E-02 | -2.555E-02 | 4.708E-02 | -2.5957E-02 | 0 |
| 3 | 11.134 | 8.4988E-02 | -1.5037E-01 | 2.4616E-01 | -1.6332E-01 | 4.057E-03 | 0 |
| 4 | 28.553 | 4.1477E-02 | -1.6505E-01 | 3.029E-01 | -2.2624E-01 | 1.7876E-02 | -1.2111E-08 |
| 5 | -12.349 | -1.75E-02 | 4.6901E-02 | -1.8437E-01 | 4.6121E-01 | -3.2769E-01 | 0 |
| 6 | 4.3415 | 5.1978E-02 | 8.8899E-03 | 6.9461E-02 | 2.2964E-01 | -1.8473E-01 | -1.5625E-08 |
| 7 | 5.4365 | 4.0285E-02 | 9.1812E-03 | 1.6327E-02 | 1.1466E-01 | -8.9106E-02 | 0 |
| 8 | 21.908 | 3.3677E-02 | -5.8411E-02 | 2.084E-02 | -1.5392E-03 | -1.3892E-03 | 0 |
| 9 | 20.325 | 1.3226E-02 | -4.1258E-02 | 3.0265E-02 | -9.5886E-03 | 1.0668E-03 | 0 |
| 10 | -1.7738 | -1.6113E-01 | 2.9877E-02 | 1.628E-02 | -8.5271E-03 | 1.1071E-03 | 0 |
| 11 | -1.0121 | -1.926E-01 | 7.815E-02 | -2.4798E-02 | 5.4338E-03 | -7.964E-04 | 5.4438E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.08 | mm | 0.0203 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.68 | mm | 0.0214 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -20.44 | mm | 0.164 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -912.48 | mm | 7.3 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.35 | mm | 0.123 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
