# Zoom lens, 15 elements, 14.332 to 146.459 mm, f/4.081 to 5.772

- lens: US8432621B2/example-1
- source: US8432621B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.332 to 146.459
- f_number: 4.081 to 5.772
- half_field_deg: 40 to 4.292
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 7 aspheric surfaces. The focal length
is 14.332 to 146.459 mm at f/4.081 to 5.772, with a half field of 40 to 4.292 degrees.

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
| 1 | 14.332 | 4.081 | 40 | 0.600 | 3.213 | 12.313 | 5.9791 | 5.036 | 12.740 |
| 2 | 46.261 | 5.624 | 13.47 | 21.258 | 3.013 | 6.895 | 0.9701 | 2.189 | 34.025 |
| 3 | 146.459 | 5.772 | 4.292 | 44.066 | 5.931 | 1.174 | 0.7991 | 1.494 | 45.699 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.6204 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.7491 | 0.3 | air |  |
| 3 | 41.5162 | 6.6415 | 1.497 / 81.54 | element 2 |
| 4 | 357.858 | 0.15 | air |  |
| 5 | 48.9188 | 4.9283 | 1.618 / 63.33 | element 3 |
| 6 | 288.911 | d6 | air |  |
| 7 | -687.6047 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.978 | 5.49 | air | asphere |
| 9 | -38.2514 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 50.487 | 0.15 | air |  |
| 11 | 25.2338 | 3.4509 | 1.80518 / 25.42 | element 6 |
| 12 | -34.3682 | d12 | air |  |
| 13 | -16.9874 | 0.9108 | 1.63387 / 23.38 | element 7, asphere |
| 14 | -11.6414 | 0.864 | 1.6968 / 55.53 | element 8 |
| 15 | -1425.5553 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 24.0151 | 2.5198 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -327.8187 | 0.15 | air | asphere |
| 19 | 29.8587 | 4.0523 | 1.618 / 63.33 | element 10 |
| 20 | -22.7427 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 422.9147 | d21 | air |  |
| 22 | 23.8537 | 9.0733 | 1.497 / 81.61 | element 12, asphere |
| 23 | -25.9203 | 5.38 | air | asphere |
| 24 | -34.4275 | 3.7999 | 1.53172 / 48.84 | element 13 |
| 25 | -15.9013 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -144.2313 | 2.9352 | 1.69895 / 30.13 | element 15 |
| 27 | -81.4366 | d27 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.7450 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 3235.153 | 1.84275E-05 | -1.54575E-07 | 5.69972E-10 | 0 |
| 8 | -0.635 | 3.66362E-05 | 3.64581E-08 | -1.24416E-09 | 0 |
| 13 | 0 | 3.93878E-06 | 0 | 0 | 0 |
| 17 | -0.916 | 4.59734E-06 | -3.83798E-07 | 8.50881E-09 | -1.29452E-10 |
| 18 | -9.237 | 1.13787E-05 | -3.88271E-07 | 8.80566E-09 | -1.34973E-10 |
| 22 | 3.131 | -3.46075E-06 | 2.00582E-07 | 1.72429E-09 | -1.34137E-11 |
| 23 | -0.832 | 9.49678E-05 | 4.91843E-07 | 1.8106E-09 | 5.03223E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.332 | mm | 0.0573 | printed | Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7450 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 46.261 | mm | 0.185 | printed | Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7450 | mm | 0.02 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 146.459 | mm | 0.586 | printed | Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7450 | mm | 0.02 | printed | Example 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, full field | 11.15 | mm | 0.15 | printed | Example 1 in text.md |
| ih_3 | image height of the chief ray, magnitude | position 3, full field | 11.15 | mm | 0.15 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 1 the printed angle gives an image height of about 10.1 mm and not the printed 11.15
  mm: the distortion of about -15 % is left to electronic correction.
- The space behind the stop (surface 16) is called variable, but the table gives only its first
  value. The values 0.9701 and 0.7991 of positions 2 and 3 come from the printed total length and
  back focus; with them the focal length of all three positions is right within 0.03 % and the image
  stays in place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
