# Zoom lens, 11 elements, 9 to 49.6 mm, f/1.4

- lens: US5048939A/example-11
- source: US5048939A
- example: NUMERICAL EXAMPLE 11 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 9 to 49.6
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 9 to 49.6 mm at f/1.4.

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
| 1 | 9 | 3926.07 | 0.57 | 16.8 | 5.53 | 3.98 | 11.02 | 5.033755 |
| 2 | 32.6 | 3926.07 | 16.19 | 1.99 | 4.72 | 3.74 | 11.26 | 5.039901 |
| 3 | 49.6 | 3926.07 | 19.13 | 2.72 | 1.05 | 3.4 | 11.6 | 5.04614 |
| 4 | 9.0243 | 1926.07 | 0.57 | 16.8 | 5.53 | 3.96 | 11.04 | 5.034925 |
| 5 | 32.612 | 1926.07 | 16.19 | 1.99 | 4.72 | 3.49 | 11.51 | 5.056748 |
| 6 | 49.474 | 1926.07 | 19.13 | 2.72 | 1.05 | 2.81 | 12.19 | 5.072998 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.28 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 32.13 | 5.86 | 1.5891 / 61.3 | element 2 |
| 3 | -103.7 | 0.2 | air |  |
| 4 | 25.88 | 3.34 | 1.5891 / 61.3 | element 3 |
| 5 | 59.08 | d5 | air |  |
| 6 | 24.44 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 10.46 | 3.54 | air |  |
| 8 | -16.34 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 12.18 | 2.7 | 1.8467 / 23.9 | element 6 |
| 10 | 383.8 | d10 | air |  |
| 11 | -17.44 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -83.33 | d12 | air |  |
| 13 | 23.6 | 3.19 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -29.84 | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 18.15 | 3.76 | 1.713 / 53.9 | element 9 |
| 17 | -64.61 | 0.2 | air |  |
| 18 | 130.4 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 11.64 | 1.43 | air |  |
| 20 | 22.68 | 3.95 | 1.5891 / 61.3 | element 11 |
| 21 | -18.1 | d21 | air | asphere |
| 22 | infinity | 2.76 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -7.3127 | -4.0758E-05 | -1.2858E-07 | -1.35E-10 | -3.1057E-11 |
| 21 | -0.3142 | 1.5319E-05 | -1.8797E-07 | -5.4387E-09 | 5.6243E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | NUMERICAL EXAMPLE 11 in text.md |
| f_2 | focal length | position 2 | 32.6 | mm | 0.13 | printed | NUMERICAL EXAMPLE 11 in text.md |
| f_3 | focal length | position 3 | 49.6 | mm | 0.198 | printed | NUMERICAL EXAMPLE 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
