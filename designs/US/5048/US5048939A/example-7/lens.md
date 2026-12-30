# Zoom lens, 11 elements, 8.8905 to 48.9 mm, f/1.4

- lens: US5048939A/example-7
- source: US5048939A
- example: NUMERICAL EXAMPLE 7 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 8.8905 to 48.9
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 8.9 to 48.9 mm at
f/1.4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d5 | d10 | d12 | d15 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.9 | 3927.16 | 0.54 | 16 | 5.27 | 3.14 | 10.43 | 0.1569402 |
| 2 | 32.2 | 3927.16 | 15.42 | 1.86 | 4.53 | 2.89 | 10.68 | 0.1662621 |
| 3 | 48.9 | 3927.16 | 18.23 | 2.58 | 1 | 2.53 | 11.04 | 0.1782234 |
| 4 | 8.8905 | 1927.16 | 0.54 | 16 | 5.27 | 3.12 | 10.45 | 0.1589714 |
| 5 | 31.983 | 1927.16 | 15.42 | 1.86 | 4.53 | 2.62 | 10.95 | 0.174127 |
| 6 | 48.325 | 1927.16 | 18.23 | 2.58 | 1 | 1.92 | 11.65 | 0.2067986 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.53 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 30.55 | 5.58 | 1.5891 / 61.3 | element 2 |
| 3 | -98.83 | 0.2 | air |  |
| 4 | 24.64 | 3.18 | 1.5891 / 61.3 | element 3 |
| 5 | 56.13 | d5 | air |  |
| 6 | 23.28 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 10.01 | 3.37 | air |  |
| 8 | -15.46 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 11.61 | 2.57 | 1.8467 / 23.9 | element 6 |
| 10 | 330 | d10 | air |  |
| 11 | -16.65 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -78.4 | d12 | air |  |
| 13 | 14.87 | 3.8 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -31.54 | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 14.18 | 4.05 | 1.713 / 53.9 | element 9 |
| 17 | -112.2 | 0.2 | air |  |
| 18 | 52.07 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 8.527 | 1.08 | air |  |
| 20 | 13.85 | 2.55 | 1.5891 / 61.3 | element 11 |
| 21 | -44.88 | d21 | air | asphere |
| 22 | infinity | 5.78 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9727 | -9.4071E-05 | 1.31E-07 | 2.417E-09 | -3.8505E-11 |
| 21 | -1.2444 | 2.8463E-05 | 1.8552E-06 | -4.1188E-08 | -5.9132E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | NUMERICAL EXAMPLE 7 in text.md |
| f_2 | focal length | position 2 | 32.2 | mm | 0.129 | printed | NUMERICAL EXAMPLE 7 in text.md |
| f_3 | focal length | position 3 | 48.9 | mm | 0.196 | printed | NUMERICAL EXAMPLE 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
