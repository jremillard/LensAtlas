# Telephoto lens, 5 elements, 1.62 mm, f/4.42

- lens: US12372755B2/embodiment-3
- source: US12372755B2
- example: Embodiment 3, in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.62
- f_number: 4.42
- half_field_deg: 11
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly and
photographing module". It has 5 elements and 10 aspheric surfaces. The focal length is 1.62 mm at
f/4.42, with a half field of 11 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.07 | air |  |
| 2 | 1.015 | 0.27 | 1.54 / 56 | element 1, asphere |
| 3 | 2.77 | 0.11 | air | asphere |
| 4 | 3.016 | 0.18 | 1.67 / 19.24 | element 2, asphere |
| 5 | 1.764 | 0.07 | air | asphere |
| 6 | 2.175 | 0.22 | 1.54 / 56 | element 3, asphere |
| 7 | 3.117 | 0.1 | air | asphere |
| 8 | -3.756 | 0.41 | 1.54 / 56 | element 4, asphere |
| 9 | -0.418 | 0.03 | air | asphere |
| 10 | 1.301 | 0.23 | 1.54 / 56 | element 5, asphere |
| 11 | 0.331 | 0.35 | air | asphere |
| 12 | infinity | 0.15 | 1.52 / 64.2 |  |
| 13 | infinity | 0.24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -1.0661E-01 | 1.6967E+01 | -4.9559E+02 | 8.1526E+03 | -8.1893E+04 | 5.0563E+05 | -1.8654E+06 |
| 3 | 0 | 3.9093E-01 | -3.319E+01 | 7.4977E+02 | -1.1041E+04 | 1.0047E+05 | -5.7887E+05 | 2.0605E+06 |
| 4 | 0 | -4.9431E-01 | -1.3635E+01 | 1.8739E+02 | -1.9706E+03 | 1.2661E+04 | -5.561E+04 | 1.6151E+05 |
| 5 | 0 | 1.1488E+00 | -2.4737E+01 | 2.7642E+02 | -2.0854E+03 | 1.0282E+04 | -3.3612E+04 | 7.0516E+04 |
| 6 | 0 | 4.4469E-01 | -1.8519E+01 | -1.3419E+03 | -1.3419E+03 | 5.4149E+03 | -1.2586E+04 | 1.1209E+04 |
| 7 | 0 | 2.3154E-01 | -1.2666E+01 | 1.3094E+02 | -9.1888E+02 | 3.9075E+03 | -9.8874E+03 | 1.3676E+04 |
| 8 | 0 | 4.4962E-01 | -1.5034E+00 | -5.8243E+00 | 1.465E+02 | -1.0338E+03 | 3.4935E+03 | -6.1506E+03 |
| 9 | 0 | -2.5732E-01 | -4.1187E-01 | -2.301E+00 | 5.9135E+01 | -2.0068E+02 | 3.0724E+02 | -2.4771E+02 |
| 10 | 0 | -4.2998E-01 | -4.0901E+00 | 2.4892E+01 | -7.2241E+01 | 1.2665E+02 | -1.3717E+02 | 8.9173E+01 |
| 11 | 0 | -8.8801E-01 | 2.005E+00 | -3.5356E+00 | 4.5004E+00 | -4.0637E+00 | 2.4749E+00 | -9.3805E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 3.6972E+06 | -2.8662E+06 |
| 3 | -4.1353E+06 | 3.5926E+06 |
| 4 | -2.2955E+05 | 6.8281E+04 |
| 5 | -8.502E+04 | 4.4415E+04 |
| 6 | 1.1216E+04 | -2.2285E+04 |
| 7 | -7.4669E+03 | -7.5267E+02 |
| 8 | 5.4883E+03 | -1.9986E+03 |
| 9 | 1.0075E+02 | -1.5545E+01 |
| 10 | -3.1733E+01 | 4.7098E+00 |
| 11 | 1.9176E-01 | -1.4992E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.62 | mm | 0.00648 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f` (calculated 1.63294). The
  patent means something else, or the number was misread.
