# Zoom lens, 15 elements, 14.147 to 146.840 mm, f/4.081 to 5.772

- lens: US8432621B2/example-7
- source: US8432621B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.147 to 146.840
- f_number: 4.081 to 5.772
- half_field_deg: 40.717 to 4.2775
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 15 elements and 7 aspheric surfaces. The focal length
is 14.147 to 146.840 mm at f/4.081 to 5.772, with a half field of 40.717 to 4.2775 degrees.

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
| 1 | 14.147 | 4.081 | 40.717 | 0.600 | 3.043 | 12.008 | 6.5483 | 4.910 | 12.721 |
| 2 | 46.304 | 5.624 | 13.457 | 20.940 | 2.838 | 6.952 | 0.9003 | 2.170 | 34.497 |
| 3 | 146.840 | 5.772 | 4.2775 | 43.909 | 6.014 | 1.158 | 0.7993 | 1.495 | 45.733 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.5901 | 2.1 | 1.8 / 29.84 | element 1 |
| 2 | 41.6355 | 0.3 | air |  |
| 3 | 41.3881 | 6.2057 | 1.497 / 81.54 | element 2 |
| 4 | 356.5805 | 0.15 | air |  |
| 5 | 49.2645 | 5.0812 | 1.618 / 63.33 | element 3 |
| 6 | 291.2036 | d6 | air |  |
| 7 | -649.7285 | 1.2 | 1.8061 / 40.73 | element 4, asphere |
| 8 | 13.6906 | 5.49 | air | asphere |
| 9 | -37.1757 | 0.9 | 1.8061 / 40.92 | element 5 |
| 10 | 51.154 | 0.15 | air |  |
| 11 | 24.9634 | 3.5401 | 1.80518 / 25.42 | element 6 |
| 12 | -33.1285 | d12 | air |  |
| 13 | -17.6831 | 1.5574 | 1.68893 / 31.07 | element 7, asphere |
| 14 | -10.5246 | 0.8337 | 1.72916 / 54.68 | element 8 |
| 15 | -1295.2616 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 24.4495 | 2.4628 | 1.58913 / 61.25 | element 9, asphere |
| 18 | -373.958 | 0.15 | air | asphere |
| 19 | 29.8785 | 3.516 | 1.618 / 63.33 | element 10 |
| 20 | -23.5453 | 0.9 | 1.90366 / 31.32 | element 11 |
| 21 | 451.3541 | d21 | air |  |
| 22 | 23.9802 | 9.2575 | 1.497 / 81.61 | element 12, asphere |
| 23 | -26.5373 | 5.38 | air | asphere |
| 24 | -34.6912 | 4.3773 | 1.53172 / 48.84 | element 13 |
| 25 | -15.5255 | 1.2 | 1.883 / 40.76 | element 14 |
| 26 | -355.9891 | 2.398 | 1.69895 / 30.13 | element 15 |
| 27 | -75.7553 | d27 | air |  |
| 28 | infinity | 4 | 1.51633 / 64.14 |  |
| 29 | infinity | 0.7450 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 2961.503 | 1.91792E-05 | -1.74334E-07 | 6.55379E-10 | 0 |
| 8 | -0.649 | 4.22418E-05 | 2.38759E-08 | -9.65725E-10 | 0 |
| 13 | 0 | 3.86819E-06 | 0 | 0 | 0 |
| 17 | -1.97 | 2.34813E-06 | -4.57924E-07 | 7.39018E-09 | -1.98059E-10 |
| 18 | 18.912 | -3.68821E-08 | -4.27789E-07 | 6.5577E-09 | -1.88865E-10 |
| 22 | 1.969 | 8.24441E-06 | 3.19108E-07 | 7.28388E-10 | -1.45104E-12 |
| 23 | -0.59 | 9.73179E-05 | 5.50685E-07 | 1.25607E-09 | 5.00731E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.147 | mm | 0.0566 | printed | Example 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.7450 | mm | 0.02 | printed | Example 7 in text.md |
| f_2 | focal length | position 2 | 46.304 | mm | 0.185 | printed | Example 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.7450 | mm | 0.02 | printed | Example 7 in text.md |
| f_3 | focal length | position 3 | 146.840 | mm | 0.587 | printed | Example 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.7450 | mm | 0.02 | printed | Example 7 in text.md |
| ih_2 | image height of the chief ray, magnitude | position 2, full field | 11.15 | mm | 0.15 | printed | Example 7 in text.md |
| ih_3 | image height of the chief ray, magnitude | position 3, full field | 11.15 | mm | 0.15 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 1 the printed angle gives an image height of about 10.1 mm and not the printed 11.15
  mm: the distortion of about -15 % is left to electronic correction.
- The space behind the stop (surface 16) is called variable, but the table gives only its first
  value. The values 0.9003 and 0.7993 of positions 2 and 3 come from the printed total length and
  back focus; with them the focal length of all three positions is right within 0.03 % and the image
  stays in place.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
