# Endoscope objective, 3 elements, 1 mm, f/2.536

- lens: US5223982A/embodiment-13
- source: US5223982A
- example: Embodiment 13 in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.536
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 1 aspheric surface. The focal length is 1 mm at f/2.536, with a
half field of 50 degrees.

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
- Half field: 50 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3234 | 1.883 / 40.78 | element 1 |
| 2 | 0.921 | 0.8003 | air |  |
| 3 | 1.2745 | 0.8084 | 1.80518 / 25.43 | element 2 |
| 4 | 7.4446 | 0.4042 | air |  |
| 5 | infinity | 0.0243 | air | stop |
| 6 | 1.2714 | 0.5012 | 1.7725 / 49.66 | element 3 |
| 7 | 91.2505 | 0.1617 | air | asphere |
| 8 | infinity | 0.5012 | 1.52 / 74 |  |
| 9 | infinity | 0.0243 | air |  |
| 10 | infinity | 0.3234 | 1.52287 / 59.89 |  |
| 11 | infinity | 0.2183 | air |  |
| 12 | infinity | 0.8084 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.05768433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | 2.8326E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
