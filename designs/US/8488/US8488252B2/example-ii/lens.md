# Zoom lens, 8 elements, 5.147 to 24.244 mm, f/3.38 to 5.83

- lens: US8488252B2/example-ii
- source: US8488252B2
- example: Example II, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.147 to 24.244
- f_number: 3.38 to 5.83
- half_field_deg: 39.62 to 9.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.147 to 24.244 mm at f/3.38 to 5.83,
with a half field of 39.62 to 9.91 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 8 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1471 | 3.37951 | 39.6206 | 0.5 | 13.2159 | 2.067 | 5.5634 | 0.507756 |
| 2 | 11.1747 | 4.26288 | 19.8103 | 6.3404 | 5.0825 | 6.0369 | 5.7503 | 0.479769 |
| 3 | 24.2442 | 5.82717 | 9.90515 | 13.0419 | 1.45 | 13.9177 | 2.5306 | 0.486992 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.85976 | 0.8 | 1.99537 / 20.7 | element 1 |
| 2 | 29.11404 | 2.9 | 1.72916 / 54.7 | element 2 |
| 3 | -53.85413 | d3 | air | asphere |
| 4 | -25.46575 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.6344 | 1.2653 | air | asphere |
| 6 | 7.75478 | 1.7 | 1.94595 / 18 | element 4 |
| 7 | 16.03039 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.71706 | 2.5 | 1.85976 / 40.6 | element 5, asphere |
| 10 | -18.88062 | 0.4 | 1.84666 / 23.8 | element 6 |
| 11 | 4.07067 | 0.6 | air |  |
| 12 | 27.20686 | 1.7 | 1.883 / 40.8 | element 7 |
| 13 | -13.21394 | d13 | air |  |
| 14 | -27.27719 | 1.8 | 1.58913 / 61.3 | element 8, asphere |
| 15 | -9.08645 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.55793E-05 | 9.89542E-08 | -2.52133E-09 | 1.88413E-11 |
| 4 | 0 | 2.21228E-04 | -2.60266E-06 | 2.80404E-08 | -2.18179E-10 |
| 5 | -4.02825 | 2.44947E-03 | -6.10416E-05 | 1.81237E-06 | -2.33467E-08 |
| 9 | -0.327967 | -2.38864E-04 | 2.0534E-06 | -2.80359E-07 | 2.49143E-07 |
| 14 | 0 | -2.1884E-04 | 2.64753E-05 | -1.4306E-06 | 2.94071E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1471 | mm | 0.0206 | printed | lens table of Example II in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.50787 | mm | 0.006 | printed | lens table of Example II in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.6206 deg, position 1 | 3.83 | mm | 0.0766 | printed | lens table of Example II in text.md |
| f_2 | focal length | position 2 | 11.1747 | mm | 0.0447 | printed | lens table of Example II in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.47994 | mm | 0.006 | printed | lens table of Example II in text.md |
| f_3 | focal length | position 3 | 24.2442 | mm | 0.097 | printed | lens table of Example II in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48735 | mm | 0.0121 | printed | lens table of Example II in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
