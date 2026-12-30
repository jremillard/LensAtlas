# Zoom lens, 15 elements, 14.228 to 147.079 mm, f/4.081 to 5.772

- lens: US8432621B2/example-5
- source: US8432621B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.228 to 147.079
- f_number: 4.081 to 5.772
- half_field_deg: 39.07 to 4.276
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 8 aspheric surfaces. The focal length
is 14.228 to 147.079 mm at f/4.081 to 5.772, with a half field of 39.07 to 4.276 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d15 | d16 | d21 | d27 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.228 | 4.081 | 39.07 | 0.600 | 3.321 | 12.192 | 6.1447 | 4.828 | 12.822 |
| 2 | 46.128 | 5.624 | 13.456 | 21.296 | 3.136 | 6.797 | 1.0687 | 2.143 | 33.929 |
| 3 | 147.079 | 5.772 | 4.276 | 43.887 | 6.038 | 1.147 | 0.8007 | 1.509 | 45.801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.3366 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.8069 | 0.3 | air |  |
| 3 | 41.5406 | 6.3243 | 1.497 / 81.54 | element 2 |
| 4 | 383.8002 | 0.15 | air |  |
| 5 | 49.1466 | 5.808 | 1.618 / 63.33 | element 3 |
| 6 | 254.251 | d6 | air |  |
| 7 | -700.7803 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 12.8607 | 5.49 | air | asphere |
| 9 | -42.5744 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 53.5012 | 0.15 | air |  |
| 11 | 24.7181 | 3.4835 | 1.80518 / 25.42 | element 6 |
| 12 | -34.4999 | d12 | air |  |
| 13 | -16.9 | 0.811 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.7885 | 0.4985 | 1.6968 / 55.53 | element 8 |
| 15 | -1152.3238 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 23.6438 | 2.5344 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -348.4591 | 0.15 | air | asphere |
| 19 | 29.883 | 3.7125 | 1.618 / 63.33 | element 10 |
| 20 | -21.6873 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 392.8662 | d21 | air |  |
| 22 | 23.657 | 9.3089 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.9667 | 5.38 | air | asphere |
| 24 | -35.9883 | 3.9867 | 1.53172 / 48.84 | element 13 |
| 25 | -15.971 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -191.6172 | 2.6864 | 1.69895 / 30.13 | element 15 |
| 27 | -77.0742 | d27 | air | asphere |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.7450 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3309.998 | 1.55574E-05 | -1.02019E-07 | 4.01846E-10 | 0 |
| 8 | -0.77 | 4.30227E-05 | 4.7396E-08 | -1.33928E-10 | 0 |
| 13 | 0 | 5.08661E-06 | 0 | 0 | 0 |
| 17 | -1.781 | 2.41364E-06 | -1.1699E-06 | 2.06488E-08 | -3.47989E-10 |
| 18 | 658.555 | -1.02181E-06 | -1.08461E-06 | 1.67956E-08 | -3.03913E-10 |
| 22 | 2.803 | 7.30987E-10 | 2.25867E-07 | 2.15579E-11 | -1.13078E-12 |
| 23 | -0.8 | 1.0711E-04 | 4.45392E-07 | 3.3402E-09 | 2.53116E-11 |
| 27 | 0 | -3.54324E-06 | 3.40959E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.228 | mm | 0.0569 | printed | Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7450 | mm | 0.02 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 46.128 | mm | 0.185 | printed | Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7450 | mm | 0.02 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 147.079 | mm | 0.588 | printed | Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7450 | mm | 0.02 | printed | Example 5 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, full field | 11.15 | mm | 0.15 | printed | Example 5 in text.md |
| ih_3 | image height of the chief ray, magnitude | position 3, full field | 11.15 | mm | 0.15 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 1 the printed angle gives an image height of about 10.1 mm and not the printed 11.15
  mm: the distortion of about -15 % is left to electronic correction.
- The space behind the stop (surface 16) is called variable, but the table gives only its first
  value. The values 1.0687 and 0.8007 of positions 2 and 3 come from the printed total length and
  back focus; with them the focal length of all three positions is right within 0.03 % and the image
  stays in place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
