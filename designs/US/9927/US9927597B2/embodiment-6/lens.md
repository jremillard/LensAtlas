# Phone lens, 6 elements, 1.5576 mm, f/2.8

- lens: US9927597B2/embodiment-6
- source: US9927597B2
- example: Embodiment 6, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.5576
- f_number: 2.8
- half_field_deg: 69
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.5576 mm at f/2.8.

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
| 1 | -2.6252 | 0.4 | 1.546 / 56.093 | asphere |
| 2 | -2.7016 | 0.1186 | air | asphere |
| 3 | -2.7661 | 0.3607 | 1.646 / 23.517 | asphere |
| 4 | -3.1802 | 0.2277 | air | asphere |
| 5 | infinity | -0.0031 | air | stop |
| 6 | 4.4697 | 0.4459 | 1.546 / 56.093 | asphere |
| 7 | -0.7361 | 0.0945 | air | asphere |
| 8 | -2.3625 | 0.2 | 1.646 / 23.517 | asphere |
| 9 | 2.1239 | 0.1033 | air | asphere |
| 10 | -3.4574 | 0.6175 | 1.546 / 56.093 | asphere |
| 11 | -0.6047 | 0.2117 | air | asphere |
| 12 | 3.7499 | 0.3 | 1.546 / 56.093 | asphere |
| 13 | 0.5505 | 0.4193 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -6.933 | 2.002E-01 | -1.784E-01 | 9.83E-02 | -4.26E-02 |
| 2 | 0 | 6.45E-01 | -8.527E-01 | 2.562E-01 | 9.672E-01 |
| 3 | -44.4863 | 6.31E-02 | -9.253E-01 | 1.9367E+00 | -5.0807E+00 |
| 4 | 0 | 2.43E-02 | -6.872E-01 | -9.938E-01 | 1.18539E+01 |
| 6 | 11.4742 | -4.645E-01 | -3.1967E+00 | 3.0955E+00 | -1.037954E+02 |
| 7 | -3.5765 | -1.1887E+00 | -2.264E+00 | 7.8103E+00 | -2.99318E+01 |
| 8 | -36.4849 | -1.1675E+00 | -3.0201E+00 | 1.52337E+01 | -1.70418E+01 |
| 9 | 3.4886 | -5.031E-01 | -4.428E-01 | 3.6697E+00 | -7.2684E+00 |
| 10 | -19.3034 | 3.04E-01 | -1.485E-01 | -4.623E-01 | 4.043E-01 |
| 11 | -0.7539 | 6.023E-01 | -1.0562E+00 | 1.4622E+00 | -1.755E-01 |
| 12 | -462.7808 | -6.904E-01 | 3.342E-01 | 1.408E-01 | -2.81E-02 |
| 13 | -4.7282 | -3.502E-01 | 3.336E-01 | -2.132E-01 | 6.86E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.5576 | mm | 0.00623 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 138 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
