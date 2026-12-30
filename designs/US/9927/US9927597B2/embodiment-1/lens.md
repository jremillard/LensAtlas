# Phone lens, 6 elements, 1.65 mm, f/2.4

- lens: US9927597B2/embodiment-1
- source: US9927597B2
- example: Embodiment 1, in text.md
- type: phone camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.65
- f_number: 2.4
- half_field_deg: 65.735
- wavelength_um: 0.5876
- reading: AI

## Description

A phone lens by Kolen from the patent "Photographic lens and photographic apparatus including the
same". It has 6 elements with 12 aspheric surfaces. The focal length is 1.65 mm at f/2.4.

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
- Half field: 65.735 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.5216 | 0.3 | 1.546 / 56.093 | asphere |
| 2 | 8.7162 | 0.0792 | air | asphere |
| 3 | 1.6455 | 0.2905 | 1.646 / 23.517 | asphere |
| 4 | 4.6824 | 0.1766 | air | asphere |
| 5 | infinity | -0.0192 | air | stop |
| 6 | 1.8654 | 0.468 | 1.546 / 56.093 | asphere |
| 7 | -1.0598 | 0.0325 | air | asphere |
| 8 | -4.1417 | 0.2 | 1.646 / 23.517 | asphere |
| 9 | 2.213 | 0.1888 | air | asphere |
| 10 | -2.1632 | 0.575 | 1.546 / 56.093 | asphere |
| 11 | -0.5954 | 0.1265 | air | asphere |
| 12 | 1.2898 | 0.3 | 1.546 / 56.093 | asphere |
| 13 | 0.4952 | 0.29 | air | asphere |
| 14 | infinity | 0.11 | air |  |
| 15 | infinity | 0.538 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -16.6006 | 1.524E-01 | -1.195E-01 | 8.67E-02 | -4.37E-02 |
| 2 | 0 | 3.432E-01 | -4.669E-01 | 5.604E-01 | 1.9329E+00 |
| 3 | -14.0741 | -1.4E-01 | -9.501E-01 | 3.3987E+00 | -3.2752E+00 |
| 4 | 0 | -3.024E-01 | 4.438E-01 | -4.0996E+00 | 1.83521E+01 |
| 6 | 12.7658 | -1.237E-01 | -3.4767E+00 | 1.50715E+01 | -6.80161E+01 |
| 7 | -4.8752 | -9.096E-01 | -9.708E-01 | 4.8801E+00 | -1.19516E+01 |
| 8 | 52.0933 | -9.756E-01 | -2.4862E+00 | 1.1815E+01 | -6.7214E+00 |
| 9 | 2.2417 | -4.969E-01 | -6.014E-01 | 3.315E+00 | -4.4648E+00 |
| 10 | -11.7298 | 1.865E-01 | -1.371E-01 | -3.945E-01 | 1.12E-02 |
| 11 | -0.8105 | 6.092E-01 | -7.33E-01 | 1.0616E+00 | -3.284E-01 |
| 12 | -34.4079 | -2.414E-01 | 1.68E-02 | 5.52E-02 | -1.3E-03 |
| 13 | -4.6207 | -2.609E-01 | 1.947E-01 | -1.25E-01 | 4.43E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.65 | mm | 0.0066 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of conditions at the end of the patent prints the full field, 131.47 degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
