# Catadioptric lens, 11 elements, 11 mm, f/2.03

- lens: US12710628B2/example-3
- source: US12710628B2
- example: Example 3, in text.md
- type: catadioptric lens
- elements: 11
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11
- f_number: 2.03
- half_field_deg: 63.04
- wavelength_um: 0.5876
- reading: AI

## Description

A catadioptric lens by Canon from a patent on bright imaging lenses with a folded beam. It has 11
elements and 8 aspheric surfaces. The light is folded between a half mirror and a second mirror
face. The focal length is 11 mm at f/2.03, with a half field of 63.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.04 degrees.
- Image: surface 21, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | -1292.458 | 3.5 | 1.48749 / 70.2 | element 1 |
| 2 | sphere | 34.444 | 13.15 | air |  |
| 3 | sphere | 99.379 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | sphere | 22.729 | 11.66 | air |  |
| 5 | even asphere | 35.646 | 2 | 1.59201 / 67 | element 3 |
| 6 | even asphere | 17.268 | 5.09 | air |  |
| 7 | sphere | 24.382 | 5.03 | 1.95375 / 32.3 | element 4 |
| 8 | sphere | 63.807 | 12.36 | air |  |
| 9 | sphere | infinity | 2.3 | air |  |
| 10 | sphere | 31.493 | 12.13 | 1.497 / 81.5 | element 5 |
| 11 | sphere | -15.201 | 1.2 | 1.8081 / 22.8 | element 6 |
| 12 | sphere | -23.009 | 0.5 | air |  |
| 13 | sphere | -102.804 | 1.5 | 1.8081 / 22.8 | element 7 |
| 14 | sphere | -39380.616 | 2.5 | air |  |
| 15 | even asphere | -182.7 | -2.5 | mirror | element 8 |
| 16 | sphere | -39380.616 | 2.5 | mirror | element 9 |
| 17 | even asphere | -182.7 | 4 | 1.59201 / 67 | element 10 |
| 18 | even asphere | -61.894 | 0.7 | air |  |
| 19 | even asphere | -152.59 | 6.3 | 1.59201 / 67 | element 11 |
| 20 | even asphere | -21.028 | 13.6 | air | to the image |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.35973E-06 | -4.69667E-09 | 2.56033E-12 | -7.77952E-16 | 1.12638E-19 |
| 5 | 0 | 8.12933E-05 | -2.98011E-07 | 7.85905E-10 | -2.20542E-12 | 2.68019E-15 |
| 6 | 0 | 8.52668E-05 | -2.16917E-07 | -1.25803E-10 | -2.48945E-12 | 4.79686E-15 |
| 15 | 0 | 7.55612E-06 | 5.10821E-08 | -3.59935E-10 | 1.35344E-12 | -2.35031E-15 |
| 17 | 0 | 7.55612E-06 | 5.10821E-08 | -3.59935E-10 | 1.35344E-12 | -2.35031E-15 |
| 18 | 0 | 8.49549E-06 | 7.19326E-08 | -8.15232E-10 | 2.85603E-12 | -3.6633E-15 |
| 19 | 0 | -5.26526E-05 | 4.46114E-07 | -1.98536E-09 | 4.22671E-12 | -3.60703E-15 |
| 20 | 0 | -1.24404E-05 | 3.08673E-07 | -9.40054E-10 | 1.39679E-12 | -4.24441E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11 | mm | 0.044 | printed | lens table of Example 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 13.6 | mm | 0.054 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
