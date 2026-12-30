# Zoom lens, 11 elements, 8.9514 to 50.7 mm, f/1.6

- lens: US5048939A/example-5
- source: US5048939A
- example: NUMERICAL EXAMPLE 5 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 8.9514 to 50.7
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 2 aspheric surfaces and a quartz plate. The focal length is 9 to 50.7 mm at f/1.6.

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
| 1 | 9 | 3933.56 | 0.74 | 12.43 | 9.25 | 4.07 | 5.51 | 8.222819 |
| 2 | 32.6 | 3933.58 | 15.37 | 0.51 | 6.52 | 3.8 | 5.78 | 8.231959 |
| 3 | 50.7 | 3933.58 | 18.1 | 2.35 | 1.95 | 3.4 | 6.18 | 8.25081 |
| 4 | 8.9514 | 1933.56 | 0.74 | 12.43 | 9.25 | 4.05 | 5.53 | 8.225419 |
| 5 | 32.373 | 1933.58 | 15.37 | 0.51 | 6.52 | 3.53 | 6.05 | 8.248194 |
| 6 | 49.944 | 1933.58 | 18.1 | 2.35 | 1.95 | 2.75 | 6.83 | 8.280827 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.45 | 0.95 | 1.8467 / 23.9 | element 1 |
| 2 | 30.55 | 5.12 | 1.5891 / 61.3 | element 2 |
| 3 | -96.98 | 0.2 | air |  |
| 4 | 25.33 | 3.21 | 1.5891 / 61.3 | element 3 |
| 5 | 70.01 | d5 | air |  |
| 6 | 23.69 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 10.5 | 3.478 | air |  |
| 8 | -16.02 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 11.96 | 2.42 | 1.8467 / 23.9 | element 6 |
| 10 | -1883 | d10 | air |  |
| 11 | -16.14 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -105.3 | d12 | air |  |
| 13 | 33.28 | 2.48 | 1.6968 / 55.5 | element 8, asphere |
| 14 | -21.28 | 2.25 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 20.16 | 3.21 | 1.5891 / 61.3 | element 9 |
| 17 | -28.7 | 0.3 | air |  |
| 18 | 83.37 | 0.9 | 1.8052 / 25.4 | element 10 |
| 19 | 11.07 | 1.61 | air |  |
| 20 | 28.88 | 3 | 1.5891 / 61.3 | element 11 |
| 21 | -19.75 | d21 | air | asphere |
| 22 | infinity | 2.76 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -17.642 | -4.2365E-05 | -5.5831E-07 | 6.1776E-09 | -5.2763E-11 |
| 21 | -0.7289 | -2.1001E-05 | 1.5507E-06 | -1.1763E-07 | 1.883E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | NUMERICAL EXAMPLE 5 in text.md |
| f_2 | focal length | position 2 | 32.6 | mm | 0.13 | printed | NUMERICAL EXAMPLE 5 in text.md |
| f_3 | focal length | position 3 | 50.7 | mm | 0.203 | printed | NUMERICAL EXAMPLE 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The patent prints r8 = 16.02. With -16.02 the printed focal lengths follow and the image stays in
  place; all other examples have a negative radius there. The minus sign was lost.
- The table was read by an AI from the text of the patent and traced before it was taken.
