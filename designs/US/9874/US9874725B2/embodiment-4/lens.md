# Wide-angle lens, 7 elements, 6.098 mm, f/1.8

- lens: US9874725B2/embodiment-4
- source: US9874725B2
- example: Embodiment 4, TABLE-US-00014 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.098
- f_number: 1.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Ability Opto-Electronics Technology Co., Ltd. from the patent "Optical image
capturing system". It has 7 elements and 14 aspheric surfaces. The focal length is 6.098 mm at
f/1.8, with a half field of 50 degrees.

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
- Half field: 50.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.02901967 | 0.883 | 1.583 / 30.2 | element 1, asphere |
| 2 | 5.246069427 | 1.629 | air | asphere |
| 3 | infinity | -0.058 | air | stop |
| 4 | 7.104154172 | 1.313 | 1.565 / 58 | element 2, asphere |
| 5 | -20.70038221 | 0.233 | air | asphere |
| 6 | 11.82227796 | 0.928 | 1.565 / 58 | element 3, asphere |
| 7 | -16.55207988 | 0.506 | air | asphere |
| 8 | -4.256687609 | 0.2 | 1.661 / 20.4 | element 4, asphere |
| 9 | -8.016165402 | 0.47 | air | asphere |
| 10 | 4.918673914 | 0.961 | 1.565 / 58 | element 5, asphere |
| 11 | 55.35325425 | 1.232 | air | asphere |
| 12 | 8.053253699 | 0.417 | 1.661 / 20.4 | element 6, asphere |
| 13 | -20.35556605 | 1.147 | air | asphere |
| 14 | -3.893600597 | 0.667 | 1.661 / 20.4 | element 7, asphere |
| 15 | 11.26565702 | 0.5 | air | asphere |
| 16 | infinity | 0.2 | 1.517 / 64.2 |  |
| 17 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 8.649097 | 8.454628E-03 | -6.379313E-04 | 5.816508E-05 | -3.304082E-06 |
| 2 | -8.244915 | 2.416371E-02 | -7.055577E-04 | 1.940041E-04 | 2.330208E-05 |
| 4 | -17.61176 | 6.363843E-03 | -9.554923E-04 | 1.033005E-04 | -8.035515E-06 |
| 5 | 24.38438 | -1.592241E-02 | 1.793967E-03 | -1.454486E-04 | 7.183543E-06 |
| 6 | -50 | -1.214596E-02 | -2.745708E-04 | 2.210746E-04 | -1.43723E-05 |
| 7 | 4.118728 | -4.956561E-03 | -2.663869E-03 | 2.036983E-04 | 2.171032E-06 |
| 8 | 0.9982007 | -6.118203E-04 | -2.045574E-03 | 7.001573E-05 | 2.698802E-05 |
| 9 | -2.954123 | -1.405816E-02 | 7.715306E-04 | -1.938468E-05 | 5.991908E-06 |
| 10 | -11.73206 | -3.35182E-04 | -2.907443E-05 | -2.355181E-05 | 6.026835E-07 |
| 11 | 50 | -2.511177E-03 | 8.80714E-05 | -2.943358E-05 | 9.971794E-07 |
| 12 | -18.00748 | -6.879697E-03 | -6.644405E-04 | -2.561903E-05 | -1.595464E-06 |
| 13 | 25.33818 | -1.990373E-03 | -1.039139E-04 | -7.707475E-06 | 1.061164E-06 |
| 14 | -0.6840666 | 1.773528E-03 | 2.936616E-04 | -2.000727E-05 | -7.266601E-07 |
| 15 | -34.78191 | -8.249557E-04 | -8.358735E-05 | 3.008132E-06 | -7.796705E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.0981 | mm | 0.0244 | printed | TABLE-US-00014 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -14.216 | mm | 0.114 | printed | TABLE-US-00014 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.494 | mm | 0.076 | printed | TABLE-US-00014 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.313 | mm | 0.0985 | printed | TABLE-US-00014 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.908 | mm | 0.111 | printed | TABLE-US-00014 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.459 | mm | 0.0757 | printed | TABLE-US-00014 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.705 | mm | 0.0696 | printed | TABLE-US-00014 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -4.264 | mm | 0.0341 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- **Doubtful values** `f_element4` (calculated -14.0282), `f_element6` (calculated 8.78101),
  `f_element7` (calculated -4.30219): patent's element focal length is at the 555 nm reference; the
  printed index 1.661 is the d-line value (~0.8% off).
