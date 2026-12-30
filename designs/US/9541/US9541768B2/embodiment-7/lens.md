# Zoom lens, 9 elements, 16.5 to 48.508 mm, f/3.55 to 6.2

- lens: US9541768B2/embodiment-7
- source: US9541768B2
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.5 to 48.508
- f_number: 3.55 to 6.2
- half_field_deg: 43.47 to 16.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Zoom lens and electronic apparatus".
It has 9 elements and 7 aspheric surfaces. The focal length is 16.5 to 48.508 mm at f/3.55 to 6.2,
with a half field of 43.47 to 16.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 16.5 | 3.55 | 43.47 | 24.65 | 1.633 | 2.811 | 18.476 |
| 2 | 26.5 | 4.39 | 28.59 | 10.754 | 2.58 | 11.016 | 18.136 |
| 3 | 48.508 | 6.2 | 16.42 | 0.5 | 3.206 | 20.775 | 29.427 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 49.588 | 1 | 1.80401 / 46.57 | element 1 |
| 2 | 12.765 | 8.704 | air |  |
| 3 | -450 | 1.62 | 1.69012 / 52.9 | element 2, asphere |
| 4 | 63.899 | 0.959 | air | asphere |
| 5 | 42.758 | 3.39 | 1.84667 / 23.79 | element 3 |
| 6 | 198.647 | d6 | air |  |
| 7 | 13.387 | 3.22 | 1.58916 / 60.6 | element 4, asphere |
| 8 | -170.889 | 2.724 | air | asphere |
| 9 | infinity | 0.8 | air | stop |
| 10 | 47.254 | 0.6 | 1.72 / 43.68 | element 5 |
| 11 | 8.331 | 5.07 | 1.497 / 81.59 | element 6 |
| 12 | -23.148 | 0.8 | air |  |
| 13 | 25.881 | 1.49 | 1.48749 / 70.42 | element 7 |
| 14 | 136.467 | d14 | air |  |
| 15 | -104.952 | 1.2 | 1.7432 / 49.3 | element 8, asphere |
| 16 | 15.985 | d16 | air | asphere |
| 17 | -39.54 | 2 | 1.72903 / 54.04 | element 9 |
| 18 | -26.799 | d18 | air | asphere |
| 19 | infinity | 2 | 1.5168 / 64.21 |  |
| 20 | infinity | 0.558 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.72903E-05 | 3.12806E-07 | -1.62631E-09 | 2.98365E-12 |
| 4 | 0 | -3.50497E-05 | 2.20597E-07 | -1.4052E-09 | -1.12369E-12 |
| 7 | 0 | -1.876E-05 | -2.86071E-07 | 1.40639E-08 | -2.39214E-10 |
| 8 | 0 | 4.24345E-05 | -1.34908E-07 | 1.02746E-08 | -2.2679E-10 |
| 15 | 0 | 6.41462E-05 | -3.96609E-06 | 1.46384E-07 | -2.30636E-09 |
| 16 | 0 | 9.43203E-05 | -4.13263E-06 | 1.49624E-07 | -2.56402E-09 |
| 18 | 0 | -2.88243E-06 | -3.06502E-08 | 7.74928E-11 | -2.57697E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.5 | mm | 0.066 | printed | lens table of Embodiment 7 in text.md |
| bf_1 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 1 | 20.352 | mm | 0.0814 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 26.5 | mm | 0.106 | printed | lens table of Embodiment 7 in text.md |
| bf_2 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 2 | 20.013 | mm | 0.0801 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 48.508 | mm | 0.194 | printed | lens table of Embodiment 7 in text.md |
| bf_3 | paraxial focus from the last surface with power, plane plates counted as thickness / index | position 3 | 31.304 | mm | 0.125 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 20.4489),
  `bf_2` (calculated 20.0991). The printed values are the sum of the last printed spaces, that is,
  the place of the image plane; the paraxial focus lies about 0.1 mm behind it, as usual for a
  best-focus image plane.
