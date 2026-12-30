# Zoom lens, 8 elements, 4.63 to 34.92 mm, f/3.73 to 6.86

- lens: US10156707B2/table-4
- source: US10156707B2
- example: Table 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 4.63 to 34.92
- f_number: 3.73 to 6.86
- half_field_deg: 41.77 to 6.73
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus and method for
manufacturing the zoom lens". It has 8 elements and 7 aspheric surfaces. The focal length is 4.63 to
34.92 mm at f/3.73 to 6.86, with a half field of 41.77 to 6.73 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 10 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 3.73119 | 41.7691 | 0.4 | 9.71788 | 4.96639 | 2.95273 | 0.600288 |
| 2 | 9 | 4.98117 | 25.6607 | 2.01602 | 4.99023 | 8.70236 | 3.7944 | 0.600594 |
| 3 | 17.7 | 6.0977 | 13.1788 | 6.4212 | 2.60992 | 12.25371 | 4.5536 | 0.600996 |
| 4 | 34.92 | 6.85529 | 6.73182 | 10.73069 | 0.57221 | 15.59826 | 3.5 | 0.601378 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.6018 | 0.4 | 1.84666 / 23.8 | element 1 |
| 2 | 10.0291 | 2.4 | 1.62263 / 58.19 | element 2 |
| 3 | -311.9862 | d3 | air | asphere |
| 4 | -85.9677 | 0.3 | 1.83481 / 42.73 | element 3 |
| 5 | 4.4709 | 2 | air |  |
| 6 | -51.9445 | 0.6 | 1.53113 / 55.9 | element 4, asphere |
| 7 | 8.4843 | 0.1 | air | asphere |
| 8 | 8.0908 | 1 | 1.94595 / 17.98 | element 5 |
| 9 | 20 | d9 | air |  |
| 10 | infinity | 0.2 | air | stop |
| 11 | 3.7526 | 2.4 | 1.58913 / 61.24 | element 6, asphere |
| 12 | -8.7294 | 0.2 | air | asphere |
| 13 | -77.3329 | 0.6 | 1.63494 / 23.96 | element 7 |
| 14 | 5.4214 | d14 | air | asphere |
| 15 | 27.1715 | 1.3 | 1.53113 / 55.9 | element 8, asphere |
| 16 | -35.0002 | d16 | air |  |
| 17 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 18 | infinity | 0.39 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.78584E-05 | 3.60592E-08 | 0 |
| 6 | 0 | -3.22885E-03 | 2.15898E-04 | -3.33463E-06 |
| 7 | 0 | -3.66232E-03 | 2.84074E-04 | -7.45119E-06 |
| 11 | 0 | -5.3788E-04 | 0 | 0 |
| 12 | 0 | 2.51208E-03 | 0 | 0 |
| 14 | 1.9047 | 1.77634E-03 | 1.99194E-04 | 7.55455E-05 |
| 15 | 0 | 1.64792E-04 | 5.11434E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | lens table of Table 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 41.7691 deg, position 1 | 3.3 | mm | 0.066 | printed | lens table of Table 4 in text.md |
| f_2 | focal length | position 2 | 9 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| f_3 | focal length | position 3 | 17.7 | mm | 0.0708 | printed | lens table of Table 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.051 | printed | lens table of Table 4 in text.md |
| f_4 | focal length | position 4 | 34.92 | mm | 0.14 | printed | lens table of Table 4 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.6 | mm | 0.051 | printed | lens table of Table 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
