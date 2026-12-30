# Telephoto lens, 16 elements, 392.03 mm, f/4.12

- lens: US7136237B2/embodiment-2
- source: US7136237B2
- example: Numerical embodiment 2 in text.md
- type: telephoto lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 392.03
- f_number: 4.12
- half_field_deg: 3.16
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 392.03 mm at f/4.12, with a half field of 3.16 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.16 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140.958 | 11.87 | 1.82075 / 45.8 | element 1 |
| 2 | -623.662 | 0.2 | 1.57159 / 13.5 | thin resin layer, element 2 |
| 3 | -1545.484 | 0.15 | air | asphere |
| 4 | 83.759 | 10.44 | 1.50885 / 68.1 | element 3 |
| 5 | 290.96 | 7.1 | air |  |
| 6 | -1470.45 | 4 | 1.84356 / 30.5 | element 4 |
| 7 | 113.299 | 0.15 | air |  |
| 8 | 67.327 | 10.53 | 1.487 / 70.4 | element 5 |
| 9 | 354.463 | 7.58 | air |  |
| 10 | 46.347 | 5.3 | 1.77373 / 26.6 | element 6 |
| 11 | 35.325 | 11.12 | air |  |
| 12 | 260.607 | 1.8 | 1.43384 / 95.1 | element 7 |
| 13 | 79.619 | 19.88 | air |  |
| 14 | infinity | 25.15 | air | stop |
| 15 | 135.093 | 1.3 | 1.87172 / 31.8 | element 8 |
| 16 | 36.159 | 5.15 | 1.487 / 70.4 | element 9 |
| 17 | -139.571 | 0.3 | air |  |
| 18 | 213.465 | 4.57 | 1.84915 / 23 | element 10 |
| 19 | -41.466 | 1.3 | 1.885 / 41 | element 11 |
| 20 | 44.79 | 9.44 | air |  |
| 21 | -190.156 | 1.3 | 1.885 / 41 | element 12 |
| 22 | 80.293 | 1.6 | air |  |
| 23 | 86.901 | 7.91 | 1.63906 / 32.8 | element 13 |
| 24 | -27.409 | 1.4 | 1.885 / 41 | element 14 |
| 25 | -392.954 | 5.18 | air |  |
| 26 | 67.383 | 0.05 | 1.57159 / 13.5 | thin resin layer, element 15, asphere |
| 27 | 76.988 | 8.73 | 1.51515 / 55.7 | element 16 |
| 28 | -52.893 | 1 | air |  |
| 29 | infinity | 2 | 1.51633 / 64.1 | plate |
| 30 | infinity | 62.48632 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 196.1625 | -9.401161E-09 | 1.032022E-13 | 6.250657E-17 | 5.916707E-21 |
| 26 | -2.484499 | -4.752855E-07 | -1.185466E-10 | 3.450231E-13 | -2.73125E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 392.03 | mm | 1.57 | printed | Numerical embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The layers of index 1.57159 are a resin with 20 % of tiny ITO particles (indium tin oxide).
- The table was read by an AI from the text of the patent and traced before it was taken.
