# Zoom lens, 9 elements, 5.2 to 15.2 mm, f/2.8 to 4.1

- lens: US5969878A/example-7
- source: US5969878A
- example: Example 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.2 to 15.2
- f_number: 2.8 to 4.1
- half_field_deg: 33.2 to 11.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 5.2 to 15.2 mm at f/2.8 to 4.1, with a half field of 33.2 to
11.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- F-number: not given in the text for every position. No expected value depends on it. Use F/4 for
  drawings.
- Field: not given in the text for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 5.2 | 2.8 | 33.2 | 15.98 | 0.4 | 1 | 5.569664 |
| 2 | 8.8 | not given | not given | 6.3 | 3.63 | 1.3 | 6.565616 |
| 3 | 15.2 | 4.1 | 11.8 | 1.6 | 14.73 | 1.03 | 5.569388 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.184 | 0.8 | 1.6968 / 55.46 | element 1 |
| 2 | 6.196 | 2.55 | air |  |
| 3 | 183.634 | 0.8 | 1.6968 / 55.46 | element 2 |
| 4 | 8.941 | 0.99 | air |  |
| 5 | 10.907 | 1.43 | 1.82027 / 29.7 | element 3, asphere |
| 6 | 39.389 | d6 | air |  |
| 7 | infinity | 0.5 | air | stop |
| 8 | 10.271 | 1.58 | 1.58313 / 59.46 | element 4, asphere |
| 9 | -41.589 | 0.1 | air |  |
| 10 | 5.695 | 1.11 | 1.7859 / 43.93 | element 5 |
| 11 | 7.037 | 1.3 | air |  |
| 12 | 23.198 | 0.8 | 1.84666 / 23.78 | element 6 |
| 13 | 5.557 | 1.28 | air |  |
| 14 | -21.659 | 1.01 | 1.48749 / 70.44 | element 7 |
| 15 | -11.793 | 0.1 | air |  |
| 16 | 12.022 | 1.49 | 1.48749 / 70.44 | element 8 |
| 17 | -32.408 | d17 | air |  |
| 18 | 28.159 | 1.19 | 1.48749 / 70.44 | element 9 |
| 19 | -33.003 | d19 | air |  |
| 20 | infinity | 2 | 1.5168 / 64.2 |  |
| 21 | infinity | 1.1 | 1.54072 / 47.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 1.04284 | 1.07502E-04 | -8.06248E-06 | 4.81929E-07 | -1.05942E-08 |
| 8 | -0.57772 | -1.17349E-05 | -3.33487E-05 | 4.24926E-06 | -1.88087E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.2 | mm | 0.0208 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.0352 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 15.2 | mm | 0.0608 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 16 is printed as -12.022 and taken as 12.022. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
