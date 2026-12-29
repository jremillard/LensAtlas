# Camera lens, 4 elements, 34.27 mm

- lens: US5739966A/embodiment-6
- source: US5739966A
- example: Embodiment 6, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 34.27
- f_number: not given
- half_field_deg: 18.2
- magnification: -0.95
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Imaging lens system". It has 4 elements
and one aspheric surface. The focal length is 34.27 mm, with a half field of 18.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 56.3051 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.303 | 1.4347 | 1.72916 / 54.68 | element 1 |
| 2 | -60.1092 | 2 | air |  |
| 3 | 12.1143 | 5.5019 | 1.6968 / 55.53 | element 2 |
| 4 | 73.5919 | 0.9826 | air |  |
| 5 | infinity | 1.1392 | air | stop |
| 6 | -77.4661 | 1.6002 | 1.84666 / 23.78 | element 3 |
| 7 | 9.4291 | 15 | air |  |
| 8 | 50.3379 | 3 | 1.83481 / 42.72 | element 4 |
| 9 | -54.072 | 30.4473 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 0 | 2.572E-06 | -6.556E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.27 | mm | 0.137 | printed | lens table of Embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.03 | mm | 0.0171 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated -2.10559). The
  patent means something else, or the number was misread.
- Object distance: calculated from the printed magnification, -0.95, like the distance of the image.
