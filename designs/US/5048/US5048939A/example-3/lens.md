# Zoom lens, 12 elements, 9.7 to 53.4 mm, f/1.8

- lens: US5048939A/example-3
- source: US5048939A
- example: NUMERICAL EXAMPLE 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.7 to 53.4
- f_number: 1.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The front group moves for focusing. It
has 12 elements, 1 aspheric surface and a quartz plate. The focal length is 9.7 to 53.4 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d12 | d24 |
|---|---|---|---|---|---|
| 1 | 9.7 | 0.71 | 13.99 | 5.62 | 4.392532 |
| 2 | 34.2 | 13.9 | 1.6 | 4.82 | 4.398684 |
| 3 | 53.4 | 16.58 | 2.74 | 1 | 4.399278 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.03 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 27.47 | 4.78 | 1.5891 / 61.3 | element 2 |
| 3 | -91 | 0.2 | air |  |
| 4 | 21.96 | 2.77 | 1.5891 / 61.3 | element 3 |
| 5 | 49.92 | d5 | air |  |
| 6 | 20.98 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 9.007 | 2.78 | air |  |
| 8 | -13.96 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 10.34 | 2.32 | 1.8467 / 23.9 | element 6 |
| 10 | 305.8 | d10 | air |  |
| 11 | -16.04 | 0.85 | 1.7215 / 29.2 | element 7 |
| 12 | -75.46 | d12 | air |  |
| 13 | 13.8 | 0.1 | 1.492 / 57.9 | element 8, asphere |
| 14 | 13.87 | 3.15 | 1.5891 / 61.3 | element 9 |
| 15 | -79.02 | 0.8 | air |  |
| 16 | infinity | 1.8 | air | stop |
| 17 | 13.47 | 3.68 | 1.5891 / 61.3 | element 10 |
| 18 | -34.56 | 0.2 | air |  |
| 19 | 11.67 | 0.85 | 1.8467 / 23.9 | element 11 |
| 20 | 6.53 | 1 | air |  |
| 21 | 11.54 | 2.5 | 1.5407 / 47.2 | element 12 |
| 22 | 28.46 | 8 | air |  |
| 23 | infinity | 5.5 | 1.5163 / 64.2 | quartz plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -1.1678 | -1.6212E-04 | 7.8253E-07 | -2.2671E-08 | 1.2615E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.7 | mm | 0.0388 | printed | NUMERICAL EXAMPLE 3 in text.md |
| f_2 | focal length | position 2 | 34.2 | mm | 0.137 | printed | NUMERICAL EXAMPLE 3 in text.md |
| f_3 | focal length | position 3 | 53.4 | mm | 0.214 | printed | NUMERICAL EXAMPLE 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints only the fourth group; everything else is as in example 2, as the text says. The
  first layer of the fourth group is a thin plastic coat with the aspheric surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
