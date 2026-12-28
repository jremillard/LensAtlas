# Miniature camera lens, 5 elements, 3.64 mm, f/2.65

- lens: US8724238B2/embodiment-4
- source: US8724238B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.65
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Monofocal optical lens
system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.64 mm at f/2.65, with a
half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.065 | air | stop |
| 2 | 1.55 | 0.854 | 1.544 / 55.9 | element 1, asphere |
| 3 | -2.03 | 0.174 | air | asphere |
| 4 | -1.062 | 0.259 | 1.64 / 23.3 | element 2, asphere |
| 5 | -3.675 | 0.154 | air | asphere |
| 6 | -13.676 | 0.332 | 1.64 / 23.3 | element 3, asphere |
| 7 | -2.169 | 0.378 | air | asphere |
| 8 | -1.206 | 0.25 | 1.535 / 56.3 | element 4, asphere |
| 9 | -1.397 | 0.259 | air | asphere |
| 10 | -1.752 | 0.34 | 1.535 / 56.3 | element 5, asphere |
| 11 | -28.571 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.031166 | -7.3068E-02 | -1.0074E-02 | -2.748E-01 | 1.8028E-01 | -4.6832E-01 | 0 | 0 |
| 3 | -1 | -1.9911E-01 | -1.2659E-01 | 5.2541E-01 | -7.2262E-01 | 2.5558E-01 | 0 | 0 |
| 4 | -2.2669 | -2.7406E-02 | 3.8154E-01 | -1.4008E-01 | -1.8107E-01 | 2.1916E-01 | 0 | 0 |
| 5 | -1.2908 | -2.3564E-02 | 2.3951E-01 | -2.4718E-01 | -2.2282E-02 | -1.2738E-01 | 0 | 0 |
| 6 | -1 | -2.358E-01 | -2.5372E-01 | -1.9222E-01 | 3.0065E-01 | -1.3658E-01 | 7.6515E-02 | 1.6716E-02 |
| 7 | -11.791 | -2.5103E-02 | -2.2861E-01 | -1.9899E-02 | 5.2153E-02 | 3.4492E-01 | 0 | 0 |
| 8 | -1.0254 | 1.784E-01 | -3.3462E-01 | 6.2401E-02 | -1.4431E-01 | 2.9557E-02 | 0 | 0 |
| 9 | -0.59038 | 1.2544E-01 | -3.2874E-02 | 1.3232E-03 | -4.1196E-03 | 5.0169E-03 | 0 | 0 |
| 10 | -0.5104 | -8.2274E-02 | 4.4844E-02 | -2.4818E-03 | -5.5504E-04 | 1.4043E-03 | 0 | 0 |
| 11 | -1 | -7.2499E-02 | -1.1838E-02 | 7.0625E-03 | -3.8816E-03 | 5.1534E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.76 | mm | 0.0141 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -30.25 | mm | 0.242 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.51 | mm | 0.0281 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
