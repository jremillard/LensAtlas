# Miniature camera lens, 4 elements, 2.4 mm, f/2.2

- lens: US8358475B2/embodiment-6
- source: US8358475B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.2
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Photographing optical lens
assembly". It has 4 elements and 8 aspheric surfaces. The focal length is 2.4 mm at f/2.2, with a
half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.88748 | 0.492 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.9201 | 0.441 | air | asphere |
| 4 | -1.02452 | 0.272 | 1.65 / 21.4 | element 2, asphere |
| 5 | -1.00268 | 0.08 | air | asphere |
| 6 | -0.74093 | 0.597 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.89092 | 0.05 | air | asphere |
| 8 | 0.91919 | 0.417 | 1.53 / 55.8 | element 4, asphere |
| 9 | 0.8373 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.449 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.00284 | -6.8299E-02 | -2.41468E-01 | 3.43952E-01 | -4.17435E-01 | -2.1066E+00 | -2.05374E-01 |
| 3 | 0 | -1.97382E-01 | -2.12478E-01 | 8.1947E-02 | -2.17479E+00 | 4.90123E+00 | -5.1593E+00 |
| 4 | -10 | -7.97702E-01 | -4.03319E-01 | 7.38922E-01 | -1.09865E-01 | 0 | 0 |
| 5 | -20 | 3.55131E-01 | -1.09292E+00 | 7.01821E-01 | -1.47252E-01 | 2.99785E-02 | 0 |
| 6 | -11.2171 | 5.30579E-01 | -9.43253E-01 | 4.45987E-01 | -5.45256E-02 | 4.81656E-02 | 0 |
| 7 | -0.502407 | -1.60754E-02 | 1.67839E-01 | -1.01533E-01 | 1.28445E-01 | 8.49875E-03 | -1.26399E-02 |
| 8 | -3.96283 | -1.1047E-01 | -3.58971E-02 | 1.12088E-01 | -8.58469E-02 | 3.18825E-02 | -5.0732E-03 |
| 9 | -1.80033 | -3.54879E-01 | 2.35907E-01 | -1.13045E-01 | 3.24706E-02 | -4.31034E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.26 | mm | 0.0981 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.93 | mm | 0.175 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 23.22 | mm | 0.186 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
