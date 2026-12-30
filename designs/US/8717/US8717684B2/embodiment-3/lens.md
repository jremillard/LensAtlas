# Wide camera lens, 11 elements, 14.33 mm, f/2.89

- lens: US8717684B2/embodiment-3
- source: US8717684B2
- example: Numerical embodiment 3, Table 3, in text.md
- type: camera lens, prime
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.33
- f_number: 2.89
- half_field_deg: 56.5
- wavelength_um: 0.5876
- reading: AI

## Description

A very wide camera lens by Canon. A steep aspheric face near the front has an antireflective
structure of tiny cones.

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
- Half field: 56.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44 | 3.4 | 1.772499 / 49.6 | element 1 |
| 2 | 26.915 | 9.3 | air |  |
| 3 | 35.337 | 3.35 | 1.696797 / 55.5 | element 2 |
| 4 | 15.123 | 18.2 | air | asphere |
| 5 | 119.451 | 2.61 | 1.696797 / 55.5 | element 3 |
| 6 | 20.354 | 0.4 | 1.516400 / 52.2 | element 4 |
| 7 | 25.788 | 8.5 | air | asphere |
| 8 | 37.975 | 1.5 | 1.834807 / 42.7 | element 5 |
| 9 | 14.286 | 9.5 | 1.720467 / 34.7 | element 6 |
| 10 | -51.586 | 4.86 | air |  |
| 11 | 340.558 | 9.96 | 1.487490 / 70.2 | element 7 |
| 12 | -10.506 | 1.5 | 1.772499 / 49.6 | element 8 |
| 13 | -14.236 | 0.15 | air |  |
| 14 | -18.747 | 1.6 | 1.804000 / 46.6 | element 9 |
| 15 | -28.924 | 1.53 | air |  |
| 16 | infinity | 5.1 | air | stop |
| 17 | -33.161 | 1.75 | 1.749500 / 35.3 | element 10 |
| 18 | 22.876 | 3.88 | 1.496999 / 81.5 | element 11 |
| 19 | -22.642 | 0.15 | air |  |
| 20 | 165.912 | 3.48 | 1.569070 / 71.3 | element 12 |
| 21 | -29.305 | 39.292 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -0.826632 | -3.02313E-06 | 1.27E-08 | 2.65686E-11 | -5.24061E-13 | 1.58414E-15 | -2.44104E-18 | 1.5996E-21 |
| 7 | -0.106378 | 3.194E-05 | -1.47462E-07 | 9.88342E-10 | 8.80888E-12 | -1.43421E-13 | 6.81223E-16 | -1.14158E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.33 | mm | 0.0573 | printed | lens table of Numerical embodiment 3, Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is printed as 41.47. The focal length follows from the table, but all parts of
  the picture are sharp 2.2 mm before that place. The file has the paraxial image distance, 39.292.
- E of surface 4 is printed as -5.24-061e-013 and read as -5.24061E-13.
- The table was read by an AI from the text of the patent and traced before it was taken.
