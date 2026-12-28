# Miniature camera lens, 5 elements, 3.66 mm, f/2.65

- lens: US8724238B2/embodiment-6
- source: US8724238B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.66
- f_number: 2.65
- half_field_deg: 30.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.66 mm at f/2.65, with a
half field of 30.2 degrees.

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
- Half field: 30.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.074 | air | stop |
| 2 | 1.434 | 0.7 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.899 | 0.191 | air | asphere |
| 4 | -1.168 | 0.336 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.199 | 0.13 | air | asphere |
| 6 | 30.832 | 0.307 | 1.64 / 23.3 | element 3, asphere |
| 7 | -3.879 | 0.567 | air | asphere |
| 8 | -0.848 | 0.25 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.017 | 0.119 | air | asphere |
| 10 | -2.598 | 0.401 | 1.535 / 56.3 | element 5, asphere |
| 11 | -76.923 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.299 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.16607 | -7.8667E-02 | -2.0583E-02 | -2.34E-01 | -5.3332E-02 | -4.6832E-01 | 0 | 0 |
| 3 | -1 | -2.0498E-01 | -2.0681E-01 | 5.2579E-01 | -7.3948E-01 | 2.5558E-01 | 0 | 0 |
| 4 | -2.5055 | -1.545E-02 | 3.5932E-01 | -1.5751E-01 | -6.5872E-02 | 2.1916E-01 | 0 | 0 |
| 5 | -1.1967 | -2.632E-02 | 2.4387E-01 | -1.2688E-01 | -7.083E-02 | -1.2738E-01 | 0 | 0 |
| 6 | -1 | -2.7136E-01 | -2.0256E-01 | -2.8335E-01 | 3.1464E-01 | -1.3658E-01 | 7.6515E-02 | 1.6716E-02 |
| 7 | -20 | 1.7616E-02 | -2.4114E-01 | 2.3706E-02 | 6.2611E-02 | 3.0695E-01 | 0 | 0 |
| 8 | -1.0492 | 1.9364E-01 | -1.9546E-01 | 1.4029E-02 | -1.26E-01 | 2.6382E-02 | 0 | 0 |
| 9 | -0.59107 | 1.5515E-01 | -9.1431E-03 | 7.3727E-03 | -8.4151E-03 | 6.5391E-04 | 0 | 0 |
| 10 | 1.0254 | -1.3204E-01 | 4.3753E-02 | -2.9693E-03 | -6.1132E-05 | 1.6225E-03 | 0 | 0 |
| 11 | -1 | -7.3365E-02 | -1.8557E-02 | 1.3225E-02 | -5.9566E-03 | 6.9961E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.87 | mm | 0.015 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.08 | mm | 0.0246 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.4 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -19.69 | mm | 0.158 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.04 | mm | 0.0403 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
