# Endoscope objective, 7 elements, 1 mm, f/3.955

- lens: US5050974A/embodiment-17
- source: US5050974A
- example: Embodiment 17 in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.955
- half_field_deg: 66.499
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 1 aspheric surface. The focal length is 1 mm at f/3.955, with a half field of
66.499 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.499 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3209 | 1.883 / 40.78 | element 1 |
| 2 | 0.6509 | 0.2375 | air |  |
| 3 | 3.4933 | 0.3402 | 1.84666 / 23.78 | element 2 |
| 4 | -1.2209 | 0.0642 | air |  |
| 5 | infinity | 0.0642 | air | stop |
| 6 | -1.0589 | 0.1926 | 1.80518 / 25.43 | element 3 |
| 7 | 1.8453 | 0.6739 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8431 | 0.0642 | air |  |
| 9 | 7.6048 | 0.1669 | 1.84666 / 23.78 | element 5 |
| 10 | 2.1084 | 0.8665 | 1.51633 / 64.15 | element 6 |
| 11 | -1.5072 | 0.1348 | air |  |
| 12 | infinity | 0.2567 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4493 | 1.52 / 74 |  |
| 14 | infinity | 0.2567 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.271 | air |  |
| 16 | 2.5636 | 0.7381 | 1.51633 / 64.15 | element 7, asphere |
| 17 | -117.1271 | 0.3087 | air |  |
| 18 | infinity | 1.2003 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2567 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.1441727 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0 | -8.1344E-03 | -4.6081E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 17 in text.md |
| ih | image height of the chief ray, magnitude | 66.499 deg | 1.0591 | mm | 0.0212 | printed | Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
