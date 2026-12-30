# Zoom lens, 5 elements, 36.3 to 70.2 mm, f/4.1 to 8

- lens: US5654830A/example-4
- source: US5654830A
- example: Example 4, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.3 to 70.2
- f_number: 4.1 to 8
- half_field_deg: 30.8 to 17.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 36.3 to 70.2 mm at f/4.1 to 8, with a half field of 30.8 to
17.15 degrees. The table gives 2 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 36.3 | 4.1 | 30.8 | 10.7227 | 10.892519 |
| 2 | 70.2 | 8 | 17.15 | 2.6825 | 46.068011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.6136 | 2.07 | 1.80518 / 25.43 | element 1, asphere |
| 2 | 19.0365 | 2.08 | air | asphere |
| 3 | 65.9753 | 1.84 | 1.69895 / 30.12 | element 2 |
| 4 | 166.6962 | 3.24 | 1.58913 / 61.18 | element 3 |
| 5 | -11.4145 | 1 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -23.104 | 3.099 | 1.58423 / 30.49 | element 4, asphere |
| 8 | -16.7126 | 4.78 | air | asphere |
| 9 | -9.9056 | 1.88 | 1.83481 / 42.72 | element 5 |
| 10 | -27.443 | d10 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.2268E-04 | -4.7355E-07 | -9.9212E-09 | 5.6471E-10 | -9.6516E-12 |
| 2 | 0 | -3.3027E-04 | 1.0777E-06 | 2.8897E-08 | -7.3282E-11 | -2.3293E-12 |
| 7 | 0 | 2.6222E-05 | -4.0884E-07 | 1.3422E-08 | -2.6062E-10 | -4.8987E-12 |
| 8 | 0 | -3.6444E-05 | -4.173E-08 | -2.7254E-08 | 5.603E-10 | -7.7202E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.3 | mm | 0.145 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.9 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 70.2 | mm | 0.281 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.1 | mm | 0.184 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
