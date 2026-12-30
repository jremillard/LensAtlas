# Zoom lens, 11 elements, 8.7995 to 48.5 mm, f/1.4

- lens: US5048939A/example-4
- source: US5048939A
- example: NUMERICAL EXAMPLE 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: finite
- focal_length_mm: 8.7995 to 48.5
- f_number: 1.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Hitachi for video cameras, with five groups. The rear group moves for focusing. It
has 11 elements, 1 aspheric surface and a quartz plate. The focal length is 8.8 to 48.5 mm at f/1.4.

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
| 1 | 8.8 | 3925.9 | 0.54 | 16.32 | 4.92 | 3.18 | 9.67 | 2.381161 |
| 2 | 31.5 | 3925.9 | 15.42 | 1.92 | 4.44 | 2.96 | 9.89 | 2.395712 |
| 3 | 48.5 | 3925.93 | 18.34 | 2.44 | 1 | 2.62 | 10.2 | 2.434562 |
| 4 | 8.7995 | 1925.91 | 0.54 | 16.32 | 4.92 | 3.16 | 9.68 | 2.391275 |
| 5 | 31.52 | 1925.93 | 15.42 | 1.92 | 4.44 | 2.72 | 10.1 | 2.436164 |
| 6 | 48.466 | 1925.9 | 18.34 | 2.44 | 1 | 2.05 | 10.8 | 2.432777 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.42 | 0.9 | 1.8467 / 23.9 | element 1 |
| 2 | 28.8 | 5.83 | 1.5891 / 61.3 | element 2 |
| 3 | -97.26 | 0.2 | air |  |
| 4 | 24.92 | 3.09 | 1.5891 / 61.3 | element 3 |
| 5 | 54.72 | d5 | air |  |
| 6 | 23.41 | 0.85 | 1.7432 / 49.3 | element 4 |
| 7 | 9.879 | 3.41 | air |  |
| 8 | -15.37 | 0.85 | 1.7432 / 49.3 | element 5 |
| 9 | 10.91 | 2.72 | 1.8467 / 23.9 | element 6 |
| 10 | 369 | d10 | air |  |
| 11 | -16.05 | 0.85 | 1.7234 / 38 | element 7 |
| 12 | -71.76 | d12 | air |  |
| 13 | 17.59 | 3.55 | 1.5891 / 61.3 | element 8, asphere |
| 14 | -48.58 | 0.8 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 16.24 | 4.97 | 1.4875 / 70.5 | element 9 |
| 17 | -29.03 | 0.2 | air |  |
| 18 | 17.87 | 0.85 | 1.8467 / 23.9 | element 10 |
| 19 | 8.923 | 1.19 | air |  |
| 20 | 13.42 | 3.43 | 1.5891 / 61.3 | element 11 |
| 21 | -119.9 | d21 | air |  |
| 22 | infinity | 5.78 | 1.5231 / 58.5 | quartz plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -2.4539 | -6.738E-05 | 3.4388E-08 | 5.2155E-10 | -2.6575E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.8 | mm | 0.0352 | printed | NUMERICAL EXAMPLE 4 in text.md |
| f_2 | focal length | position 2 | 31.5 | mm | 0.126 | printed | NUMERICAL EXAMPLE 4 in text.md |
| f_3 | focal length | position 3 | 48.5 | mm | 0.194 | printed | NUMERICAL EXAMPLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are the settings for an object at 4 m, positions 4 to 6 for 2 m. The text says
  "photographing distance", counted here from surface 23 to the object. The settings for infinity
  are not printed. The image stays in one place at all six settings, as it should.
- The table was read by an AI from the text of the patent and traced before it was taken.
