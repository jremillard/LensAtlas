# Small camera lens with a mirror and one gradient-glass lens, embodiment 49

- lens: US5973850A/embodiment-49
- source: US5973850A
- example: Embodiment 49
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.25
- f_number: 2.8
- half_field_deg: 31.4
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens whose light path is folded by a reflecting surface, so that it fits in a thin
device. The long rear lens is made of gradient glass. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.4 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.9669 | 1 | 1.69680/55.53 |  |
| 2 | 2.4193 | 1.2 | air | asphere |
| 3 | -67.8885 | 2.8884 | 1.52542/55.78 |  |
| 4 | infinity | 3.8741 | 1.52542/55.78 |  |
| 5 | -5.675 | 1.9707 | air | asphere |
| 6 | infinity | 1.398 | air | stop |
| 7 | infinity | 13.1793 | gradient 1 |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1887 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -3.329E-03 | -8.0505E-04 | -2.8153E-04 |
| 5 | 0 | 2.6838E-04 | -3.7978E-04 | 0 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -8.1099E-03 | 1.0747E-05 |
| 1 | 0.4861 | 1.68042 | -8.1073E-03 | 1.0747E-05 |
| 1 | 0.6563 | 1.66553 | -8.111E-03 | 1.0747E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.25 | mm | 0.013 | printed | heading of embodiment 49 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii behind the reflecting surface with the sign that follows the light
  after the reflection. The table here is unfolded, so surface 5 is (with its aspheric terms) given
  the other sign. Only then do the printed focal length and image distance follow.
- The reflecting surface is drawn as a plane inside the unfolded path. It has no effect on the focal
  length or the image.
- The table prints the radius of surface 1 as 9.9669. With it neither the printed focal length nor
  the printed image distance follows. With 6.9669 they do, so this is taken for a misprint and
  corrected here.
- The table was read by an AI from the text of the patent and traced before it was taken.
