# Camera lens, 3 elements, 100 mm, f/4.68

- lens: US5754347A/embodiment-8
- source: US5754347A
- example: Embodiment 8 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.68
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 3
elements and 2 aspheric surfaces. The focal length is 100 mm at f/4.68, with a half field of 29.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent uses P for 1 + K; its P is reduced by 1 here.
- All lengths are given for a focal length of 100.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.1529 | 11.6159 | 1.49241 / 57.66 | element 1, asphere |
| 2 | 78.5132 | 2.2529 | air |  |
| 3 | -78.4187 | 3.4552 | 1.58423 / 30.49 | element 2 |
| 4 | 19.541 | 2.9318 | air | asphere |
| 5 | 32.5892 | 6.1552 | 1.58423 / 30.49 | element 3 |
| 6 | -73.1826 | 0.691 | air |  |
| 7 | infinity | 75.86196 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | -4.7627E-07 | 1.1484E-08 | 5.1955E-12 | -3.4233E-13 | 1.6985E-15 |
| 4 | 0 | 1.6966E-06 | -1.7162E-07 | 5.6388E-09 | -6.4267E-11 | 2.7802E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 8 in text.md |
| f3_over_f | focal length of element 3 divided by that of the lens |  | 0.39 |  | 0.006 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
