# Zoom lens, 11 elements, 8.8 to 48.4 mm, f/1.4

- lens: US5048939A/example-6
- source: US5048939A
- example: NUMERICAL EXAMPLE 6 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 8.8 to 48.4
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 8.8 to 48.4 mm at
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
| 1 | 8.8 | 3924.94 | 0.54 | 15.93 | 5.34 | 3.14 | 15.02 | 0.8290143 |
| 2 | 18.4 | 3924.94 | 10.28 | 5.25 | 6.28 | 3.08 | 15.08 | 0.8300502 |
| 3 | 48.4 | 3924.94 | 18.19 | 2.62 | 1 | 2.58 | 15.58 | 0.8317449 |
| 4 | 8.8026 | 1924.94 | 0.54 | 15.93 | 5.34 | 3.12 | 15.04 | 0.8291674 |
| 5 | 18.399 | 1924.94 | 10.28 | 5.25 | 6.28 | 2.99 | 15.17 | 0.8263129 |
| 6 | 48.364 | 1924.94 | 18.19 | 2.62 | 1 | 2.02 | 16.14 | 0.8642257 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.46 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 30.6 | 5.58 | 1.5891 / 61.3 | element 2 |
| 3 | -98.75 | 0.2 | air |  |
| 4 | 24.64 | 3.18 | 1.5891 / 61.3 | element 3 |
| 5 | 56.26 | d5 | air |  |
| 6 | 23.28 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 9.96 | 3.37 | air |  |
| 8 | -15.56 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 11.6 | 2.57 | 1.8467 / 23.9 | element 6 |
| 10 | 365.5 | d10 | air |  |
| 11 | -16.61 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -79.36 | d12 | air |  |
| 13 | 22.45 | 2.99 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -30.13 | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 18.13 | 3.76 | 1.713 / 53.9 | element 9 |
| 17 | -64.9 | 0.2 | air |  |
| 18 | 133.9 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 11.65 | 1.43 | air |  |
| 20 | 23.02 | 3.95 | 1.5891 / 61.3 | element 11 |
| 21 | -16.83 | d21 | air | asphere |
| 22 | infinity | 2.76 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -7.6074 | -4.3604E-05 | -1.8207E-07 | -6.3223E-10 | -3.1962E-11 |
| 21 | -0.2864 | 1.4695E-05 | -2.6289E-07 | -4.7793E-09 | -1.8961E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.8 | mm | 0.0352 | printed | NUMERICAL EXAMPLE 6 in text.md |
| f_2 | focal length | position 2 | 18.4 | mm | 0.0736 | printed | NUMERICAL EXAMPLE 6 in text.md |
| f_3 | focal length | position 3 | 48.4 | mm | 0.194 | printed | NUMERICAL EXAMPLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
