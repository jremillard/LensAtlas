# Zoom lens, 11 elements, 8.8 to 48.4 mm, f/1.4

- lens: US5048939A/example-8
- source: US5048939A
- example: NUMERICAL EXAMPLE 8 in text.md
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
| 1 | 8.8 | 3933.61 | 1.2 | 13.31 | 5.94 | 2.84 | 9.02 | 4.078112 |
| 2 | 33.6 | 3933.61 | 14.13 | 2.52 | 3.8 | 2.58 | 9.28 | 4.074037 |
| 3 | 48.4 | 3933.6 | 16.07 | 3.39 | 1 | 2.28 | 9.58 | 4.054351 |
| 4 | 8.8095 | 1933.61 | 1.2 | 13.31 | 5.94 | 2.82 | 9.04 | 4.078139 |
| 5 | 33.564 | 1933.61 | 14.13 | 2.52 | 3.8 | 2.31 | 9.55 | 4.08669 |
| 6 | 48.297 | 1933.6 | 16.07 | 3.39 | 1 | 1.72 | 10.14 | 4.087373 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.12 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 29.79 | 6.66 | 1.5891 / 61.3 | element 2 |
| 3 | -92.66 | 0.2 | air |  |
| 4 | 21.46 | 3.36 | 1.5891 / 61.3 | element 3 |
| 5 | 43.46 | d5 | air |  |
| 6 | 41.31 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 11.63 | 2.98 | air |  |
| 8 | -18.81 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 13.91 | 2.25 | 1.8467 / 23.9 | element 6 |
| 10 | 92.72 | d10 | air |  |
| 11 | -12.07 | 0.85 | 1.7352 / 41.1 | element 7 |
| 12 | -50.7 | d12 | air |  |
| 13 | 11.27 | 3.78 | 1.5891 / 61.3 | element 8, asphere |
| 14 | infinity | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 13.37 | 3.23 | 1.6968 / 55.5 | element 9 |
| 17 | 552.2 | 0.2 | air |  |
| 18 | 162.8 | 0.85 | 1.8052 / 25.4 | element 10 |
| 19 | 10.53 | 0.77 | air |  |
| 20 | 9.645 | 2.79 | 1.6584 / 50.9 | element 11 |
| 21 | -300.1 | d21 | air | asphere |
| 22 | infinity | 2.76 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.7565 | -4.3097E-05 | 2.7697E-07 | 1.6271E-09 | -2.3119E-11 |
| 21 | -418 | 3.0423E-04 | 4.6912E-06 | -1.6911E-07 | 2.9879E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.8 | mm | 0.0352 | printed | NUMERICAL EXAMPLE 8 in text.md |
| f_2 | focal length | position 2 | 33.6 | mm | 0.134 | printed | NUMERICAL EXAMPLE 8 in text.md |
| f_3 | focal length | position 3 | 48.4 | mm | 0.194 | printed | NUMERICAL EXAMPLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
