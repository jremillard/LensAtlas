# Camera lens, 3 elements, 100 mm, f/2.82

- lens: US7072123B2/embodiment-1
- source: US7072123B2
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.82
- half_field_deg: 33.8
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of three single elements by Fujinon for a small electronic camera, in numbers for f = 100 mm.
The stop is behind the first lens. The first two lenses are plastic with aspheric faces, the third
is glass with a flat rear face.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.941 | 25.8 | 1.50842 / 56.3 | element 1, asphere |
| 2 | 131.128 | 7.57 | air |  |
| 3 | infinity | 13.18 | air | stop |
| 4 | -26.712 | 25.23 | 1.50842 / 56.3 | element 2, asphere |
| 5 | -33.867 | 2.24 | air | asphere |
| 6 | 133.027 | 42.06 | 1.7725 / 49.6 | element 3 |
| 7 | infinity | 14.02 | air |  |
| 8 | infinity | 14.02 | 1.51872 / 64.2 | cover glass |
| 9 | infinity | 33.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.92991E-06 | -7.83187E-08 | 2.50919E-10 | 1.31058E-11 | -6.81459E-14 | -2.74598E-15 | -3.66954E-18 | 1.00611E-18 | 2.59926E-21 | -3.39517E-22 | 3.52483E-24 | -1.12132E-26 |
| 4 | 0 | 0 | -1.21244E-07 | 0 | 1.22558E-10 | 0 | -7.11993E-14 | 0 | 2.0364E-17 | 0 | -2.85987E-21 | 0 | 1.53995E-25 |
| 5 | 0 | 2.01572E-05 | -4.01059E-07 | -4.68207E-10 | 8.91352E-11 | 1.46585E-13 | -1.40465E-14 | -3.21433E-17 | 1.06408E-18 | 1.49572E-20 | -1.98647E-22 | 2.03867E-25 | 2.59759E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 33.85 | mm | 0.5 | printed | Embodiment 1 in text.md |
| f1 | focal length of the first lens | d line | 157.2 | mm | 0.7 | printed | Table 3 (f1/f = 1.572) |
| f3 | focal length of the third lens | d line | 172.1 | mm | 0.7 | printed | Table 3 (f3/f = 1.721) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives all lengths for f = 100 mm, but the aspheric coefficients of this embodiment for
  f = 1 mm: they are 10^-2 to 10^-1 for the low powers. Taken as printed no picture forms. Here
  every A_n is divided by 100^(n-1). With this the lens is sharp to 0.5 mm of 100 mm. The terms of
  odd powers count with the distance from the axis.
- The patent gives K as 1 in its own formula, which is a sphere (K = 0 here).
- The patent prints 33.08 mm as the last space, but also a back focal length of 57.1 mm without the
  cover glass, which gives 33.85 mm. The calculated paraxial image is at 33.97 mm. The number from
  the back focal length is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
