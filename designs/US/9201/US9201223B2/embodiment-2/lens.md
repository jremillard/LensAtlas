# Camera lens, 6 elements, 22.99 mm, f/2.56

- lens: US9201223B2/embodiment-2
- source: US9201223B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 22.99
- f_number: 2.56
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens, camera and hand-held data
terminal device". It has 6 elements and 2 aspheric surfaces. The focal length is 22.99 mm at f/2.56,
with a half field of 32.5 degrees. The table gives it focused at infinity and at one near distance,
to a magnification of -0.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | object distance | d10 |
|---|---|---|
| 1 | infinity | 11.29 |
| 2 | 469.55 | 12.129 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.042 | 1 | 1.68893 / 31.16 | element 1, asphere |
| 2 | 32.587 | 0.1 | air |  |
| 3 | 17.848 | 2.33 | 1.883 / 40.8 | element 2 |
| 4 | -21.421 | 0.8 | air |  |
| 5 | infinity | 4.39 | air | stop |
| 6 | -8.787 | 0.8 | 1.68893 / 31.16 | element 3 |
| 7 | 24.308 | 3.01 | 1.83481 / 42.72 | element 4 |
| 8 | -19.079 | 0.1 | air |  |
| 9 | -59.475 | 2.36 | 1.77387 / 47.25 | element 5 |
| 10 | -14.339 | d10 | air | asphere |
| 11 | -13.524 | 1.2 | 1.6727 / 32.17 | element 6 |
| 12 | -22.904 | 5.619 | air |  |
| 13 | infinity | 1.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.500035 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -6.48729E-05 | -3.64206E-07 | 9.41909E-09 | -2.27481E-10 |
| 10 | 0 | 5.05271E-05 | 3.24752E-07 | -1.48743E-09 | 3.86782E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.99 | mm | 0.092 | printed | lens table of Embodiment 2 in text.md |
| magnification_2 | magnification | position 2 | -0.05 |  | 0.0006 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 10 of the patent changes with the object distance. The table gives all
  printed settings.
- The object distance of the near setting is not printed. It was calculated so that the image falls
  on the image plane, and the printed magnification then follows.
