# Camera lens, 6 elements, 10.5 mm, f/2.88

- lens: US9918003B2/lens-table-3
- source: US9918003B2
- example: Lens table 3, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.5
- f_number: 2.88
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Control apparatus, image pickup apparatus,
image pickup system, lens apparatus, control method, and non-transitory computer-readable storage
medium". It has 6 elements and 12 aspheric surfaces. The focal length is 10.5 mm at f/2.88.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -14.915 | 1.3 | 1.62041 / 60.3 | element 1, asphere |
| 2 | 69.09 | 2.67 | air | asphere |
| 3 | 5.672 | 1.4 | 1.5924 / 68.3 | element 2, asphere |
| 4 | -7.487 | 0.5 | air | asphere |
| 5 | -9.447 | 0.8 | 1.80518 / 25.4 | element 3, asphere |
| 6 | -22.1 | 0.1 | air | asphere |
| 7 | infinity | 0.1 | air | stop |
| 8 | 3.929 | 1.2 | 1.64 / 60.1 | element 4, asphere |
| 9 | 2.484 | 3.48 | air | asphere |
| 10 | 6.037 | 1.8 | 1.5924 / 68.3 | element 5, asphere |
| 11 | 21.097 | 0.5 | air | asphere |
| 12 | 13.374 | 1 | 1.84666 / 23.8 | element 6, asphere |
| 13 | 6.94 | 3.065559 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 3.23218 | -3.054E-04 | 4.53521E-05 |
| 2 | -90 | 1.5913E-04 | 5.15981E-05 |
| 3 | -1.64767 | 2.27739E-03 | -6.09668E-06 |
| 4 | -7.5114 | 2.83658E-04 | 7.4196E-05 |
| 5 | 8.775 | 1.90647E-04 | 7.09546E-04 |
| 6 | 7.06211 | -1.2988E-03 | 6.54962E-04 |
| 8 | -0.769118 | -1.53255E-03 | -1.23634E-04 |
| 9 | -0.982229 | 2.5172E-04 | -1.95089E-04 |
| 10 | -4.3931 | 2.05043E-03 | -1.72957E-05 |
| 11 | 30.4604 | 9.28199E-04 | -1.81115E-04 |
| 12 | 5.49088 | -1.18023E-03 | 3.4333E-05 |
| 13 | 2.34608 | -3.33103E-03 | 1.61864E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.5 | mm | 0.051 | printed | lens table of Lens table 3 in text.md |
| bf | paraxial focus from the last surface of the table |  | 3.06 | mm | 0.0122 | printed | lens table of Lens table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
