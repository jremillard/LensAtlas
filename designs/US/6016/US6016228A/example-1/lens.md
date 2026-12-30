# Zoom lens, 8 elements, 8.9 to 26.699 mm, f/2.001 to 3.087

- lens: US6016228A/example-1
- source: US6016228A
- example: Example 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.9 to 26.699
- f_number: 2.001 to 3.087
- half_field_deg: 33.877 to 11.666
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co. Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 8.9 to 26.699 mm at f/2.001 to 3.087, with a half field of
33.877 to 11.666 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d7 | d8 | d14 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 2.001 | 33.877 | 1 | 20.729 | 13.551 | 8.547 | 5.97 | 1.999875 |
| 2 | 15.4 | 2.304 | 19.983 | 13.278 | 8.451 | 8.628 | 9.453 | 9.988 | 1.999317 |
| 3 | 26.699 | 3.087 | 11.666 | 19.838 | 1.892 | 1.444 | 8.71 | 17.915 | 1.997608 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.5313 | 5 | 1.49241 / 57.66 | element 1 |
| 2 | 235.4481 | d2 | air |  |
| 3 | 33.3406 | 1.6 | 1.7725 / 49.62 | element 2 |
| 4 | 10.562 | 9.1557 | air |  |
| 5 | -25.617 | 1.5 | 1.48749 / 70.44 | element 3 |
| 6 | 54.361 | 3.5 | 1.80279 / 25.26 | element 4 |
| 7 | -173.1864 | d7 | air | asphere |
| 8 | infinity | d8 | air | stop |
| 9 | 34.4931 | 4.8 | 1.49241 / 57.66 | element 5, asphere |
| 10 | -19.8304 | 0.15 | air |  |
| 11 | 10.4305 | 4.7402 | 1.603 / 65.48 | element 6 |
| 12 | 24.3138 | 0.0772 | air |  |
| 13 | 25.4055 | 1.1165 | 1.84666 / 23.78 | element 7 |
| 14 | 8.6566 | d14 | air |  |
| 15 | 34.8911 | 4 | 1.49241 / 57.66 | element 8 |
| 16 | -21.9889 | d16 | air |  |
| 17 | infinity | 1.6 | 1.5242 / 70.2 | filter or cover plate |
| 18 | infinity | 2.63 | 1.54425 / 67 | filter or cover plate |
| 19 | infinity | 1 | air |  |
| 20 | infinity | 1 | 1.5 / 60 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | -2.0185E-05 | -1.0045E-07 | 2.1313E-09 | -1.7474E-11 |
| 9 | 0 | -5.7976E-05 | 1.4379E-07 | -2.0236E-09 | 6.3183E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 15.4 | mm | 0.0616 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 26.699 | mm | 0.107 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
