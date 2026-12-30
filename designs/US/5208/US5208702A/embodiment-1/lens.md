# Endoscope objective, 5 elements, 1 mm

- lens: US5208702A/embodiment-1
- source: US5208702A
- example: Embodiment 1 in text.md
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
| 1 | 26.9528 | 0.3583 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8818 | 0.9849 | air |  |
| 3 | -20.9482 | 1.1354 | 1.84666 / 23.78 | element 2 |
| 4 | -2.2149 | 0.0671 | air |  |
| 5 | infinity | 1.4493 | air | stop |
| 6 | 3.9822 | 0.2158 | 1.84666 / 23.78 | element 3 |
| 7 | 2.0462 | 1.1098 | 1.58913 / 60.97 | element 4 |
| 8 | -26.5803 | 0.1013 | air | asphere |
| 9 | 4.3309 | 0.6529 | 1.51633 / 64.15 | element 5 |
| 10 | infinity | 1.1943 | 1.54814 / 45.78 |  |
| 11 | infinity | 0.3185 | 1.52287 / 59.89 |  |
| 12 | infinity | -0.05667519 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 0 | 2.6364E-02 | 2.2972E-02 | -2.4589E-03 | -1.5767E-04 |
| 8 | 0 | -3.1167E-01 | 3.1984E-02 | 3.6913E-03 | -6.7621E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 1.3137 for the height of the image and a full field of 120 degrees. At 60
  degrees the calculated height is 1.4346 for an object at infinity; at 57 degrees it is 1.312, as
  printed. So do embodiments 1, 3, 4 and 10, and embodiment 2 at 70 degrees. So the lens was
  probably calculated for a full field of 114 degrees, and the table is right. The height is not
  compared.
- The patent uses a formula in which a sphere has P = 1. The conic constant K of this table is that
  number minus 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
