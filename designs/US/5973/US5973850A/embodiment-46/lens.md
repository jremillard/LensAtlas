# Small camera lens with a mirror and one gradient-glass lens, embodiment 46

- lens: US5973850A/embodiment-46
- source: US5973850A
- example: Embodiment 46
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.0
- f_number: 2.8
- half_field_deg: 32.1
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
- Half field: 32.1 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.6924 | 0.7 | 1.77250/49.60 |  |
| 2 | 2.6149 | 2.8443 | air | asphere |
| 3 | infinity | 2.5448 | air |  |
| 4 | 8.854 | 0.8 | 1.84666/23.78 |  |
| 5 | -84.7224 | 0.8027 | air |  |
| 6 | infinity | 1.0477 | air | stop |
| 7 | -15.762 | 16.899 | gradient 1 |  |
| 8 | -141.4639 | 1 | air |  |
| 9 | infinity | 0.75 | 1.48749/70.21 |  |
| 10 | infinity | 1.19 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | -6.6412E-03 | 4.1496E-03 | -2.0583E-04 |

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.7 | -6.4846E-03 | 6.6853E-05 |
| 1 | 0.4861 | 1.714 | -6.4392E-03 | 6.6853E-05 |
| 1 | 0.6563 | 1.694 | -6.5041E-03 | 6.6853E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.012 | printed | heading of embodiment 46 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii behind the reflecting surface with the sign that follows the light
  after the reflection. The table here is unfolded, so surfaces 4 and 5 are given the other sign.
  Only then do the printed focal length and image distance follow.
- The radius of the gradient lens (surface 7) keeps its printed sign: the text says that this lens
  is concave toward the object, and that the lens before the stop is biconvex.
- The reflecting surface is drawn as a plane inside the unfolded path. It has no effect on the focal
  length or the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
