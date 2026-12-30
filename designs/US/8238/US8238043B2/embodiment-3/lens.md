# Camera lens, 4 elements, 6.21 mm, f/2.67

- lens: US8238043B2/embodiment-3
- source: US8238043B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.21
- f_number: 2.67
- half_field_deg: 33.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Ricoh Company, Ltd. from the patent "Imaging lens system and imaging apparatus". It
has 4 elements and one aspheric surface. The focal length is 6.21 mm at f/2.67, with a half field of
33.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.87 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.3 | 2 | 2.003 / 28.3 | element 1 |
| 2 | 1.8 | 1.74 | air |  |
| 3 | infinity | 0.2 | air | stop |
| 4 | 8.05 | 1.82 | 1.804 / 46.5 | element 2 |
| 5 | -2.16 | 1.14 | 1.699 / 30 | element 3 |
| 6 | 17.05 | 0.61 | air |  |
| 7 | infinity | 1.8 | 1.801 / 45.4 | element 4 |
| 8 | -4.31 | 4.5 | air | asphere |
| 9 | infinity | 0.8 | 1.517 / 64.2 |  |
| 10 | infinity | 0.037683 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.61 | 9.767E-04 | 1.055E-04 | -2.262E-06 | 5.975E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.21 | mm | 0.0248 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
