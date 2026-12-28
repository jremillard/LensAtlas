# Wide-angle lens, 8 elements, 3.73 mm, f/1.48

- lens: US12481131B2/embodiment-4
- source: US12481131B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.73
- f_number: 1.48
- half_field_deg: 54
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 3.73 mm at f/1.48, with a half field of 54 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 54.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.04 | 1 | 1.62 / 60.3 | element 1 |
| 2 | 3.19 | 2.478 | air |  |
| 3 | 9.89 | 1.442 | 1.686 / 18.4 | element 2, asphere |
| 4 | 15.07 | 1.353 | air | asphere |
| 5 | -5.03 | 1.252 | 1.804 / 46.6 | element 3 |
| 6 | -4.88 | 0.236 | air |  |
| 7 | infinity | -0.136 | air | stop |
| 8 | 11.67 | 2.161 | 1.804 / 46.6 | element 4 |
| 9 | -7 | 0.25 | air |  |
| 10 | -11.07 | 0.6 | 1.923 / 18.9 | element 5 |
| 11 | 24.65 | 0.1 | air |  |
| 12 | 6.67 | 2.217 | 1.729 / 54.7 | element 6 |
| 13 | -16.55 | 0.05 | air |  |
| 14 | 18.13 | 0.6 | 1.534 / 56 | element 7, asphere |
| 15 | 13.19 | 1.198 | air | asphere |
| 16 | -14.65 | 0.65 | 1.639 / 23.5 | element 8, asphere |
| 17 | -38.21 | 1 | air | asphere |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 1.852 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 2.93287 | 1.7205768E-03 | 1.8634657E-05 | 3.2623922E-05 | -6.2296147E-06 | 4.7127648E-07 | -1.3511912E-08 |
| 4 | 24.0033 | 3.692328E-03 | 2.0126025E-04 | 6.6030944E-06 | 2.6585934E-06 | -6.9690721E-07 | 1.1893762E-08 |
| 14 | -0.474574 | 2.3698629E-03 | -1.8399681E-04 | 8.125637E-05 | -8.6098867E-06 | 2.2145308E-07 | 0 |
| 15 | -29.7009 | 2.6516793E-03 | -3.5330702E-04 | 1.0779027E-04 | -4.8793368E-06 | -3.130454E-07 | 0 |
| 16 | 19.8974 | -1.1974569E-02 | -3.3646251E-04 | 2.9669116E-04 | -5.3688156E-06 | -3.2127156E-06 | 1.9921297E-07 |
| 17 | 69.6791 | -5.8920556E-03 | -2.1419215E-04 | 3.6165869E-04 | -4.4956372E-05 | 2.615479E-06 | -7.3206116E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.73 | mm | 0.0149 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.93 | mm | 0.0474 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 37.65 | mm | 0.301 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 43.09 | mm | 0.345 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -8.21 | mm | 0.0657 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 6.8 | mm | 0.0544 | printed | TABLE-US-00009 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -94.46 | mm | 0.756 | printed | TABLE-US-00009 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -37.6 | mm | 0.301 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
