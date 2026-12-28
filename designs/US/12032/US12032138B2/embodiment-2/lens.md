# Wide-angle lens, 5 elements, 1.684 mm, f/2.22

- lens: US12032138B2/embodiment-2
- source: US12032138B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.684
- f_number: 2.22
- half_field_deg: 50.02
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical image
capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.684 mm at
f/2.22, with a half field of 50.02 degrees.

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
- Half field: 50.016 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.97937667 | 0.283 | 1.671 / 19.23 | element 1, asphere |
| 2 | -2.766100658 | 0.403 | air | asphere |
| 3 | infinity | 0.042 | air | stop |
| 4 | 150 | 0.47 | 1.535 / 55.69 | element 2, asphere |
| 5 | -1.320256086 | 0.105 | air | asphere |
| 6 | -1.763158783 | 0.233 | 1.671 / 19.23 | element 3, asphere |
| 7 | -4.88257828 | 0.146 | air | asphere |
| 8 | -1.060344276 | 0.638 | 1.535 / 55.69 | element 4, asphere |
| 9 | -0.399705416 | 0.025 | air | asphere |
| 10 | 1.514808839 | 0.299 | 1.635 / 23.96 | element 5, asphere |
| 11 | 0.476405413 | 0.411 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.17 |  |
| 13 | infinity | 0.548 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -147.0777 | 3.699569E-03 | 3.245019E-01 | -1.003466E+00 | 1.860093E+00 | -2.251013E+00 | 1.782496E+00 | -8.803621E-01 |
| 2 | -36.32542 | 1.687659E-01 | -3.789573E-01 | 8.299876E-01 | -1.264922E+00 | 1.165597E+00 | -4.299424E-01 | -1.671518E-01 |
| 4 | -2000 | -1.031791E+00 | 3.327667E+01 | -6.386845E+02 | 5.200207E+03 | 1.085601E+04 | -5.825026E+05 | 4.828334E+06 |
| 5 | -10.06771 | -2.710119E+00 | 3.080427E+01 | -3.876034E+02 | 2.776574E+03 | -1.134702E+04 | 2.530955E+04 | -2.690087E+04 |
| 6 | 5.888426 | -1.954072E+00 | -7.127676E+00 | 3.916744E+02 | -5.956888E+03 | 4.533356E+04 | -1.945592E+05 | 4.796585E+05 |
| 7 | -37.47356 | -2.060609E+00 | 1.737426E+01 | -6.889238E+01 | 5.792732E+00 | 7.509005E+02 | -2.460669E+03 | 3.670281E+03 |
| 8 | -7.595179 | -1.732212E+00 | 1.316862E+01 | -2.754234E+00 | -2.803493E+02 | 1.238657E+03 | -2.548177E+03 | 2.86505E+03 |
| 9 | -4.186605 | -2.398094E+00 | 1.521252E+01 | -7.367453E+01 | 2.546801E+02 | -5.757976E+02 | 8.157391E+02 | -6.926264E+02 |
| 10 | -2.571593 | 1.000524E-01 | -5.059211E-01 | 7.922488E-01 | -1.063512E+00 | 1.004279E+00 | -5.957268E-01 | 2.134818E-01 |
| 11 | -5.798978 | 6.022806E-02 | -1.955728E-01 | 1.572461E-01 | -1.125854E-01 | 8.564636E-02 | -4.954112E-02 | 1.746708E-02 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 2.44335E-01 | -2.89823E-02 |
| 2 | 1.980069E-01 | -4.854151E-02 |
| 4 | -1.762832E+07 | 2.478881E+07 |
| 5 | 8.252187E+03 | 0 |
| 6 | -6.342984E+05 | 3.491022E+05 |
| 7 | -2.721441E+03 | 8.146193E+02 |
| 8 | -1.707251E+03 | 4.238514E+02 |
| 9 | 3.213721E+02 | -6.261223E+01 |
| 10 | -4.260135E-02 | 3.651073E-03 |
| 11 | -3.301626E-03 | 2.564064E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.6843 | mm | 0.00674 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.246 | mm | 0.098 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.441 | mm | 0.0195 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.202 | mm | 0.0336 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 0.894 | mm | 0.00715 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.224 | mm | 0.00979 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element1` (calculated 12.3628): element focal length evidently computed at
  the 555 nm reference wavelength while the index of this high-dispersion lens is the d-line value.
- **Doubtful value** `f_element3` (calculated -4.24004): same, 1.671/19.23 index vs 555 nm focal
  length.
