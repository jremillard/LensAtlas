# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-2
- source: US5208702A
- example: Embodiment 2 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements and 2 aspheric surfaces. The focal length is 1 mm, with a half field
of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.9302 | 0.4011 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8938 | 1.1054 | air |  |
| 3 | -9.7941 | 1.2474 | 1.84666 / 23.78 | element 2 |
| 4 | -2.2534 | 0.0747 | air |  |
| 5 | infinity | 1.6148 | air | stop |
| 6 | 3.8553 | 0.2169 | 1.84666 / 23.78 | element 3 |
| 7 | 2.1578 | 1.2396 | 1.56873 / 63.16 | element 4 |
| 8 | -42.2973 | 0.2023 | air | asphere |
| 9 | 5.2064 | 0.7308 | 1.51633 / 64.15 | element 5 |
| 10 | infinity | 1.3369 | 1.54814 / 45.78 |  |
| 11 | infinity | 0.3565 | 1.52287 / 59.89 |  |
| 12 | infinity | -0.04512978 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | -1.2677E-03 | 1.3626E-02 | -1.0468E-03 | 8.2808E-07 |
| 8 | 0 | -2.8698E-01 | 2.2277E-02 | 2.0339E-03 | -3.0968E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.4706 for the height of the image and a full field of 120 degrees. At 60
  degrees the calculated height is 1.1826 for an object at infinity; at 70 degrees it is 1.470, as
  printed. Embodiments 1, 3, 4 and 10 fit at 57 degrees in the same way. So the lens was probably
  calculated for a full field of 140 degrees, and the table is right. The height is not compared.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
