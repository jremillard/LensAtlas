# Phone lens, 6 elements, 1.544 mm, f/2.8

- lens: US9927597B2/embodiment-7
- source: US9927597B2
- example: Embodiment 7, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.544
- f_number: 2.8
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.544 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 69 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.5179 | 0.3988 | 1.546 / 56.093 | asphere |
| 2 | -2.5908 | 0.1145 | air | asphere |
| 3 | -2.801 | 0.3836 | 1.646 / 23.517 | asphere |
| 4 | -2.4875 | 0.1816 | air | asphere |
| 5 | infinity | 0.0013 | air | stop |
| 6 | 9.3373 | 0.4253 | 1.546 / 56.093 | asphere |
| 7 | -0.7325 | 0.072 | air | asphere |
| 8 | -2.4338 | 0.2 | 1.646 / 23.517 | asphere |
| 9 | 2.1339 | 0.1092 | air | asphere |
| 10 | -3.4147 | 0.6172 | 1.546 / 56.093 | asphere |
| 11 | -0.6012 | 0.2223 | air | asphere |
| 12 | 4.168 | 0.3 | 1.546 / 56.093 | asphere |
| 13 | 0.5587 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.8266 | 2.004E-01 | -1.786E-01 | 9.93E-02 | -4.28E-02 |
| 2 | 0 | 6.432E-01 | -8.519E-01 | 2.531E-01 | 9.648E-01 |
| 3 | -40.3463 | 4.65E-02 | -9.299E-01 | 1.9843E+00 | -5.0733E+00 |
| 4 | 0 | 3.96E-02 | -6.868E-01 | -1.0132E+00 | 1.23089E+01 |
| 6 | 151.8627 | -3.788E-01 | -3.2427E+00 | 1.8658E+00 | -9.35713E+01 |
| 7 | -3.6099 | -1.1804E+00 | -2.3365E+00 | 6.9893E+00 | -2.60123E+01 |
| 8 | -42.154 | -1.1843E+00 | -3.0898E+00 | 1.51871E+01 | -1.60047E+01 |
| 9 | 3.4183 | -5.029E-01 | -4.524E-01 | 3.6536E+00 | -7.3001E+00 |
| 10 | -22.2619 | 3.007E-01 | -1.581E-01 | -4.698E-01 | 4.086E-01 |
| 11 | -0.7563 | 6.022E-01 | -1.0588E+00 | 1.4543E+00 | -1.796E-01 |
| 12 | -597.1241 | -6.791E-01 | 3.277E-01 | 1.399E-01 | -2.69E-02 |
| 13 | -4.7166 | -3.463E-01 | 3.328E-01 | -2.13E-01 | 6.74E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.544 | mm | 0.00618 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 138 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
