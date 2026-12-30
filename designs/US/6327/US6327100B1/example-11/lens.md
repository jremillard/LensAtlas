# Zoom lens, 9 elements, 38.9 to 131 mm, f/5.02 to 13.94

- lens: US6327100B1/example-11
- source: US6327100B1
- example: Example 11, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.9 to 131
- f_number: 5.02 to 13.94
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens". It has 9 elements and 5
aspheric surfaces. The focal length is 38.9 to 131 mm at f/5.02 to 13.94. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d11 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 38.9 | 5.021 | not given | 1.7 | 3.89423 | 4.46489 | 7.103509 |
| 2 | 68 | 7.8 | not given | 5.52766 | 3.92395 | 1.80147 | 20.33928 |
| 3 | 131 | 13.937 | not given | 9.35963 | 0.7 | 0.95 | 51.908426 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.0913 | 2 | 1.48749 / 70.23 | element 1, asphere |
| 2 | -49.498 | 0.1 | air |  |
| 3 | -45.7408 | 1 | 1.79952 / 42.22 | element 2 |
| 4 | 39.8705 | d4 | air |  |
| 5 | 94.4892 | 1.35 | 1.60562 / 43.7 | element 3, asphere |
| 6 | -10.7208 | 0.8994 | 1.7859 / 44.2 | element 4 |
| 7 | -32.2467 | 0.8223 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | 48.6685 | 0.777 | 1.7859 / 44.2 | element 5 |
| 10 | 11.6896 | 4.7359 | 1.57099 / 50.8 | element 6 |
| 11 | -15.8138 | d11 | air | asphere |
| 12 | -7.9539 | 0.75 | 1.7725 / 49.6 | element 7, asphere |
| 13 | -94.6627 | 3.7 | 1.74 / 28.28 | element 8 |
| 14 | -16.602 | 1.577 | air |  |
| 15 | -11.7913 | 1.1 | 1.7725 / 49.6 | element 9, asphere |
| 16 | -36.3246 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.1561E-06 | 5.4935E-08 | -6.675E-09 | 2.2399E-10 |
| 5 | 0 | -2.0608E-05 | -5.5658E-07 | 1.098E-08 | -1.4641E-10 |
| 11 | 0 | 1.8044E-04 | -4.3057E-06 | 1.8028E-07 | -2.6432E-09 |
| 12 | 0 | 3.2466E-04 | -2.9739E-06 | 1.3414E-07 | -1.0713E-09 |
| 15 | 0 | 2.71E-05 | 1.1157E-06 | -9.0648E-09 | 8.899E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.9 | mm | 0.156 | printed | lens table of Example 11 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.103 | mm | 0.0284 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Example 11 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.339 | mm | 0.0814 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 131 | mm | 0.524 | printed | lens table of Example 11 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.907 | mm | 0.208 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the radius of surface 6 is printed as 10.7208 and taken as -10.7208. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  at every position and the sharpest picture.
