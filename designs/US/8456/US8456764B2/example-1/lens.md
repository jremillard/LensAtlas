# Projection lens, 13 elements, 6.88 mm, f/2.6

- lens: US8456764B2/example-1
- source: US8456764B2
- example: Example 1, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.88
- f_number: 2.6
- half_field_deg: 57.88
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Hon Hai from the patent "Projection lens". It has 13 elements with 6 aspheric
surfaces. The focal length is 6.88 mm at f/2.6, with a half field of 57.88 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1000 from surface 1.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 57.88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -508.4628 | 4.78 | 1.525279 / 55.95076 | asphere |
| 2 | 22.473 | 7.5859 | air | asphere |
| 3 | 48.5448 | 1.9267 | 1.846663 / 23.7848 |  |
| 4 | 22.7058 | 4.0303 | air |  |
| 5 | 47.3721 | 1.7692 | 1.568882 / 62.9518 |  |
| 6 | 14.4793 | 1.378 | air |  |
| 7 | 22.9313 | 2.5584 | 1.607265 / 26.6466 | asphere |
| 8 | 21.3923 | 8.2923 | air | asphere |
| 9 | -15.2335 | 1.312 | 1.496997 / 81.608379 |  |
| 10 | 31.8029 | 1.7422 | air |  |
| 11 | 442.136 | 2.7459 | 1.805181 / 25.45643 |  |
| 12 | -38.0691 | 0.1723 | air |  |
| 13 | 22.2031 | 7.5543 | 1.59551 / 39.1794 |  |
| 14 | -67.9256 | 9.4496 | air |  |
| 15 | 24.7114 | 5.6374 | 1.523073 / 58.64 |  |
| 16 | -8.7947 | 0.53 | 1.8348 / 42.72067 |  |
| 17 | 125.8937 | 0.1797 | air |  |
| 18 | 14.8533 | 2.8606 | 1.59551 / 39.179 |  |
| 19 | -14.9614 | 0.3301 | air |  |
| 20 | -20.2317 | 0.54 | 1.801004 / 34.967 |  |
| 21 | 9.6393 | 3.14 | 1.487489 / 70.441164 |  |
| 22 | -56.2764 | 0.0917 | air |  |
| 23 | 32.3994 | 4.1226 | 1.497103 / 81.55958 | asphere |
| 24 | -14.3817 | 21.2126 | air | asphere |
| 25 | infinity | 1.05 | 1.5168 / 64.167336 | plane plate |
| 26 | infinity | 1.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.84452E-05 | 3.8969759E-09 | -4.156304E-11 | 3.76177E-14 | 4.255158E-17 | -8.673124E-20 | 4.1814714E-23 |
| 2 | 0 | -2.740758E-05 | 1.96457E-07 | -1.10146E-10 | -1.8478E-12 | 4.08194E-15 | -1.68406E-18 | -2.61457E-21 |
| 7 | 0 | 1.55098E-04 | 4.76688E-07 | -2.711809E-09 | -1.846338E-11 | -1.05529E-13 | 1.402946E-18 | 4.003488E-18 |
| 8 | 0 | 2.0515958E-04 | 3.2798852E-07 | -1.4012442E-09 | -6.1800932E-11 | -4.1146619E-13 | 4.2128063E-15 | -5.0116886E-19 |
| 23 | 9.6548 | 2.609278E-05 | 4.877031E-07 | 3.936323E-08 | -2.1622675E-10 | -7.0692107E-11 | 2.964878E-12 | -3.4508637E-14 |
| 24 | 0 | 1.70005004E-04 | -3.5921082E-06 | 3.0429385E-07 | -8.9582332E-09 | 1.0963808E-10 | 4.275925E-13 | -1.3636601E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.88 | mm | 0.0275 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text does not give its place. It is chosen by ray tracing: with the stop at this surface
  the picture is sharp over the whole field.
- The table was read by an AI from the text of the patent and traced before it was taken.
