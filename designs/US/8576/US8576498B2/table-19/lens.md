# Miniature camera lens, 5 elements, 3.64 mm, f/2.8

- lens: US8576498B2/table-19
- source: US8576498B2
- example: Table 19, TABLE-US-00019 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.64
- f_number: 2.8
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Optical imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 3.64 mm at f/2.8, with a half field of
31 degrees.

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
- Half field: 31.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.601949 | 0.556 | 1.53 / 55.8 | element 1, asphere |
| 2 | -146.146049 | 0.062 | air | asphere |
| 3 | infinity | 0.008 | air | stop |
| 4 | 4.628866 | 0.391 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.679397 | 0.416 | air | asphere |
| 6 | -8.439197 | 0.508 | 1.535 / 56.3 | element 3, asphere |
| 7 | -2.007234 | 0.608 | air | asphere |
| 8 | -0.808228 | 0.289 | 1.607 / 26.6 | element 4, asphere |
| 9 | -1.17808 | 0.07 | air | asphere |
| 10 | 1.075468 | 0.596 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.089824 | 0.405 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.511 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.961127 | -1.23067E-02 | -5.22076E-03 | 2.71318E-03 | -5.55961E-03 | 4.07225E-03 | 0 | 0 |
| 2 | 20 | 2.8222E-03 | 9.39532E-02 | -1.64406E-01 | 1.84195E-01 | -9.72212E-02 | 0 | 0 |
| 4 | 8.17125 | -1.13399E-01 | 1.19094E-01 | -1.73535E-01 | 1.34584E-01 | -9.56996E-02 | 0 | 0 |
| 5 | 0.955319 | -1.21421E-01 | 7.88987E-02 | -6.01553E-02 | 1.04269E-01 | -6.11421E-02 | 0 | 0 |
| 6 | 20 | -8.98736E-02 | -1.88241E-01 | 3.88412E-01 | -7.89076E-01 | 6.29515E-01 | 0 | 0 |
| 7 | -8.31356 | -1.65464E-01 | -6.7736E-02 | 1.21137E-01 | -1.72041E-01 | 7.93465E-02 | 0 | 0 |
| 8 | -5.93838 | -6.54219E-02 | -2.43177E-02 | 8.9644E-02 | -1.64081E-02 | -1.15833E-02 | 2.7255E-03 | 0 |
| 9 | -3.97892 | -4.85093E-02 | -3.87999E-02 | 8.67309E-02 | -3.88205E-02 | 1.29346E-02 | -2.93373E-03 | 0 |
| 10 | -7.52866 | -1.62316E-01 | -1.42159E-02 | 3.41635E-02 | -1.41233E-02 | -6.80762E-04 | 1.73516E-03 | -2.64387E-04 |
| 11 | -4.10697 | -1.14341E-01 | 3.43945E-02 | -6.84089E-03 | -8.78604E-05 | 1.19797E-04 | 2.19126E-05 | -6.10152E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.64 | mm | 0.0146 | printed | TABLE-US-00019 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00019 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.38 | mm | 0.035 | printed | TABLE-US-00019 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.79 | mm | 0.0383 | printed | TABLE-US-00019 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00019 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.87 | mm | 0.079 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
