# Zoom lens, 6 elements, 6.8 to 19.6 mm, f/4.06 to 6

- lens: US7630146B2/example-5
- source: US7630146B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.8 to 19.6
- f_number: 4.06 to 6
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Two-unit zoom lens and image pickup apparatus
equipped with same". It has 6 elements and 6 aspheric surfaces. The focal length is 6.8 to 19.6 mm
at f/4.06 to 6. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 4 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d10 |
|---|---|---|---|---|---|
| 1 | 6.8 | 4.06 | not given | 20.75 | 9.44 |
| 2 | 13.74 | 5.12 | not given | 5.93 | 13.5 |
| 3 | 19.6 | 6 | not given | 1.59 | 16.93 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.031 | 0.5 | 1.497 / 81.54 | element 1, asphere |
| 2 | 11.216 | 1.15 | 1.84666 / 23.78 | element 2, asphere |
| 3 | 17.084 | d3 | air | asphere |
| 4 | infinity | -0.04 | air | stop |
| 5 | 4.769 | 1.6 | 1.72916 / 54.68 | element 3, asphere |
| 6 | 7.779 | 1.2 | 1.497 / 81.54 | element 4 |
| 7 | 2.631 | 0.5 | air | asphere |
| 8 | 5.876 | 1.75 | 1.72916 / 54.68 | element 5 |
| 9 | -7.129 | 1.35 | 1.94595 / 17.98 | element 6 |
| 10 | -17.837 | d10 | air | asphere |
| 11 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 12 | infinity | 0.5 | air |  |
| 13 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 14 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 7.11373E-04 | -8.0619E-06 | 8.20716E-08 | -5.91372E-10 |
| 2 | 1.699 | -1.00477E-04 | -3.22516E-06 | 1.27304E-08 | -6.8492E-10 |
| 3 | 0 | 4.52048E-04 | 0 | -2.01824E-05 | -3.56969E-06 |
| 5 | 0 | -8.7121E-04 | -2.0352E-04 | 3.9875E-05 | -3.56969E-06 |
| 7 | 0 | -4.3434E-03 | -2.0031E-03 | 5.09009E-04 | -8.25084E-05 |
| 10 | 0 | -4.99676E-04 | 8.47866E-05 | -2.01824E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.8 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 10.93 | mm | 0.0437 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 13.74 | mm | 0.055 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 14.98 | mm | 0.0599 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 19.6 | mm | 0.0784 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 18.41 | mm | 0.0736 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
