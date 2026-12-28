# Wide-angle lens, 6 elements, 1.38 mm, f/2.39

- lens: US10317646B2/embodiment-12
- source: US10317646B2
- example: Embodiment 12, TABLE-US-00044 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.39
- half_field_deg: 57
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging module, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.38 mm at f/2.39, with a half field of 57 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.074 | 0.242 | 1.545 / 56.1 | element 1, asphere |
| 2 | 0.98 | 0.387 | air | asphere |
| 3 | infinity | -0.2 | air |  |
| 4 | 0.986 | 0.415 | 1.545 / 56.1 | element 2, asphere |
| 5 | 1.837 | 0.207 | air | asphere |
| 6 | infinity | 0.02 | air | stop |
| 7 | -58.243 | 0.416 | 1.545 / 56.1 | element 3, asphere |
| 8 | -1.095 | 0.31 | air | asphere |
| 9 | 2.774 | 0.89 | 1.545 / 56.1 | element 4, asphere |
| 10 | -0.96 | 0.146 | air | asphere |
| 11 | -0.392 | 0.307 | 1.671 / 19.5 | element 5, asphere |
| 12 | -0.845 | 0.045 | air | asphere |
| 13 | 0.751 | 0.573 | 1.544 / 56 | element 6, asphere |
| 14 | 1 | 0.4 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -53.407 | 1.719E-01 | -8.9135E-02 | 2.9759E-02 | 7.7062E-03 | -5.2819E-03 | 8.8746E-05 | 0 |
| 2 | -0.33661 | -2.4223E-01 | -2.5285E-01 | 5.6222E+00 | -2.0785E+01 | 3.6419E+01 | -2.4593E+01 | 0 |
| 4 | -2.5109 | 8.9935E-03 | -5.2655E-01 | 8.1653E+00 | -3.3556E+01 | 7.3483E+01 | -6.7765E+01 | 0 |
| 5 | 0.47769 | 7.0212E-01 | -6.1251E-01 | 3.0453E+01 | -1.6357E+02 | 5.0306E+02 | 0 | 0 |
| 7 | 90 | -2.1196E-02 | 9.0829E-01 | -7.5641E+00 | 4.695E+01 | -9.1351E+01 | 0 | 0 |
| 8 | -0.18586 | -3.443E-01 | -4.9504E-01 | 3.1282E+00 | -1.7878E+01 | 3.0915E+01 | 0 | 0 |
| 9 | -0.81204 | -2.0571E-01 | 5.4543E-01 | -2.0218E+00 | 4.6414E+00 | -6.673E+00 | 3.7273E+00 | 0 |
| 10 | -0.45938 | -5.2909E-01 | 3.2837E+00 | -7.6957E+00 | 9.4631E+00 | -6.5629E+00 | 2.1438E+00 | 0 |
| 11 | -1.2847 | 1.5934E+00 | -3.5587E+00 | 6.6211E+00 | -1.0622E+01 | 9.7173E+00 | -3.4072E+00 | 0 |
| 12 | -5.2066 | 6.2672E-02 | 5.0163E-01 | -8.1444E-01 | 4.2664E-01 | 6.9747E-02 | -1.3301E-01 | 3.1694E-02 |
| 13 | -2.8364 | -3.2145E-01 | 2.5558E-01 | -1.6229E-01 | 4.0832E-02 | 5.6959E-03 | -3.9165E-03 | 4.2285E-04 |
| 14 | -1.3471 | -3.255E-01 | 2.3054E-01 | -1.2702E-01 | 4.8187E-02 | -1.2087E-02 | 1.7249E-03 | -1.0243E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00044 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.56 | mm | 0.0125 | printed | TABLE-US-00044 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.33 | mm | 0.0266 | printed | TABLE-US-00044 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.04 | mm | 0.0163 | printed | TABLE-US-00044 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.43 | mm | 0.0114 | printed | TABLE-US-00044 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.5 | mm | 0.051 | printed | TABLE-US-00044 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00044 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
