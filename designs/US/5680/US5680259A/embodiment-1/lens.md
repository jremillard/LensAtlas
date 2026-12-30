# Wide-angle lens with four plastic elements, 2.24 mm, f/1.44

- lens: US5680259A/embodiment-1
- source: US5680259A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.24
- f_number: 1.44
- half_field_deg: 60.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Wide angle lens". It has 4 elements
and 8 aspheric surfaces. The focal length is 2.24 mm at f/1.44, with a half field of 60.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.549 | 1.6 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 3.723 | 1.87 | air | asphere |
| 3 | 30.581 | 1.6 | 1.49018 / 57.8 | element 2, asphere |
| 4 | 3.299 | 3.91 | air | asphere |
| 5 | 9.048 | 2.62 | 1.49018 / 57.8 | element 3, asphere |
| 6 | -4.873 | 0.5 | air | asphere |
| 7 | 17.769 | 2.62 | 1.49018 / 57.8 | element 4, asphere |
| 8 | -4.484 | 0 | air | asphere |
| 9 | infinity | 4.53 | 1.51633 / 64.1 | cover plate |
| 10 | infinity | 2.265347 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.04008E-04 | 6.2491E-07 | -4.38395E-08 | 1.16815E-09 |
| 2 | 0 | 2.22072E-04 | -8.68853E-06 | -2.17717E-08 | -3.2636E-10 |
| 3 | 0 | -3.87078E-04 | 1.20468E-06 | -4.04703E-08 | 1.17481E-09 |
| 4 | 0 | 1.66014E-04 | -8.62906E-06 | -2.17528E-08 | -3.26363E-10 |
| 5 | 0 | -1.90004E-03 | -1.87519E-05 | -4.40205E-08 | -3.51066E-10 |
| 6 | 0 | 9.63231E-04 | 2.93183E-05 | 2.60976E-08 | -3.92873E-10 |
| 7 | 0 | -1.61728E-03 | -1.87977E-05 | -4.40311E-08 | -3.51069E-10 |
| 8 | 0 | 1.12627E-03 | 2.91085E-05 | 2.59785E-08 | -3.92916E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.24 | mm | 0.025 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length comes out 0.8 percent longer than printed, and in the same way in both
  embodiments of the patent. Radii and curvatures of the two tables agree with each other, so this
  is no misprint; the printed value may be for a shorter wavelength.
- Surface 5: the table prints the radius 9.048 and the curvature 0.111052, which is a radius of
  9.0048. The radius of the table is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
