# Telephoto lens with a diffractive surface, 391.86 mm, f/2.88

- lens: US8526124B2/embodiment-2
- source: US8526124B2
- example: Numerical Embodiment 2, in text.md
- type: camera lens, telephoto
- elements: 13
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 391.86
- f_number: 2.88
- half_field_deg: 3.161
- wavelength_um: 0.5876
- reading: AI

## Description

A long camera lens by Canon. A diffractive surface between two elements takes away part of the color
error, so the lens can be short and light.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Diffractive surface: optical path added = C2 r² + C4 r⁴ + …, in mm, for 0.5876 um in the first
  order.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.161 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 265.091 | 14.97 | 1.48749 / 70.2 | element 1, asphere |
| 2 | -685.063 | 93.73 | air |  |
| 3 | 113.622 | 4.8 | 1.72047 / 34.7 | element 2, asphere |
| 4 | 71.801 | 24.65 | 1.43875 / 94.9 | diffractive, element 3 |
| 5 | -436.025 | 46.22 | air |  |
| 6 | 521.226 | 4.59 | 1.80809 / 22.8 | element 4 |
| 7 | -224.196 | 3.5 | 1.83400 / 37.2 | element 5 |
| 8 | 96.56 | 58.62 | air |  |
| 9 | infinity | 9 | air | stop |
| 10 | 141.177 | 1.4 | 1.80610 / 33.3 | element 6 |
| 11 | 35.67 | 7.59 | 1.74320 / 49.3 | element 7 |
| 12 | -373.015 | 3 | air |  |
| 13 | -262.313 | 3.55 | 1.84666 / 23.9 | element 8 |
| 14 | -62.08 | 1.8 | 1.60311 / 60.6 | element 9 |
| 15 | 55.796 | 2.85 | air |  |
| 16 | -864.562 | 1.8 | 1.69680 / 55.5 | element 10 |
| 17 | 64.939 | 6.26 | air |  |
| 18 | 78.669 | 4.13 | 1.61340 / 44.3 | element 11 |
| 19 | -1963.213 | 0.15 | air |  |
| 20 | 80.944 | 5.9 | 1.65412 / 39.7 | element 12 |
| 21 | -108.306 | 1.8 | 1.80809 / 22.8 | element 13 |
| 22 | -722.366 | 15 | air |  |
| 23 | infinity | 2.2 | 1.51633 / 64.1 | filter |
| 24 | infinity | 50.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -1.69132 | -1.62516E-08 | -4.69782E-13 | -1.1528E-17 | 9.66984E-22 |
| 3 | 0.075783 | 9.88754E-09 | 3.11094E-12 | -5.74829E-18 | 4.92984E-20 |

| surface | C2 | C4 | C6 | C8 | C10 | C12 | C14 | C16 | C18 | C20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 4 | -2.30995E-05 | -1.65751E-09 | 3.19712E-13 | 4.22082E-16 | -1.57461E-19 | -8.39652E-23 | 2.04106E-26 | 3.85013E-29 | -1.93466E-32 | 2.60903E-36 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 391.86 | mm | 1.57 | printed | lens table of Numerical Embodiment 2 |
| bf | paraxial image distance from the last surface |  | 50.01 | mm | 0.2 | printed | Numerical Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half field is calculated from the printed image height of 21.64 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
