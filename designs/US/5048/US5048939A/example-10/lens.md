# Zoom lens, 11 elements, 8.9 to 49 mm, f/1.4

- lens: US5048939A/example-10
- source: US5048939A
- example: NUMERICAL EXAMPLE 10 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 8.9 to 49
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 8.9 to 49 mm at f/1.4.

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
| 1 | 8.9 | 3930.66 | 0.63 | 15.54 | 5.41 | 3.13 | 9.87 | 6.430042 |
| 2 | 32.9 | 3930.65 | 15.56 | 1.58 | 4.45 | 2.89 | 10.11 | 6.431351 |
| 3 | 49 | 3930.65 | 18.19 | 2.4 | 1 | 2.56 | 10.44 | 6.423511 |
| 4 | 8.909 | 1930.66 | 0.63 | 15.54 | 5.41 | 3.11 | 9.89 | 6.430584 |
| 5 | 32.858 | 1930.65 | 15.56 | 1.58 | 4.45 | 2.63 | 10.37 | 6.441989 |
| 6 | 48.957 | 1930.65 | 18.19 | 2.4 | 1 | 1.99 | 11.01 | 6.458767 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.46 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 30.6 | 5.45 | 1.5891 / 61.3 | element 2 |
| 3 | -98.72 | 0.2 | air |  |
| 4 | 24.65 | 3.2 | 1.5891 / 61.3 | element 3 |
| 5 | 56.35 | d5 | air |  |
| 6 | 25.83 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 10.42 | 3.55 | air |  |
| 8 | -15.56 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 11.6 | 2.45 | 1.8467 / 23.9 | element 6 |
| 10 | 365.5 | d10 | air |  |
| 11 | -16.61 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -79.36 | d12 | air |  |
| 13 | 22.66 | 2.92 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -30.41 | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 19.58 | 3.52 | 1.713 / 53.9 | element 9 |
| 17 | -72.97 | 0.2 | air |  |
| 18 | 78.7 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 11.69 | 1.41 | air |  |
| 20 | 23.06 | 4 | 1.5891 / 61.3 | element 11 |
| 21 | -16.86 | d21 | air | asphere |
| 22 | infinity | 2.76 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -8.7423 | -3.5619E-05 | -1.7166E-07 | -3.9764E-09 | -6.528E-12 |
| 21 | -0.205 | 1.3388E-05 | -5.133E-07 | -1.4074E-09 | -5.3122E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.9 | mm | 0.0356 | printed | NUMERICAL EXAMPLE 10 in text.md |
| f_2 | focal length | position 2 | 32.9 | mm | 0.132 | printed | NUMERICAL EXAMPLE 10 in text.md |
| f_3 | focal length | position 3 | 49 | mm | 0.196 | printed | NUMERICAL EXAMPLE 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
