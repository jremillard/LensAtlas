# Small camera lens with a mirror and one gradient-glass lens, embodiment 47

- lens: US5973850A/embodiment-47
- source: US5973850A
- example: Embodiment 47
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.18
- f_number: 2.8
- half_field_deg: 22.2
- wavelength_um: 0.5876
- reading: AI

## Description

A small camera lens whose light path is folded by a reflecting surface, so that it fits in a thin
device. The long rear lens is made of gradient glass. From Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Index: n(r) = N0 + N1 r² + N2 r⁴ + …, where r is the distance from the axis. It does not change
  along the axis.

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.2 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.0804 | 2.5 | 1.52542/55.78 |  |
| 2 | infinity | 2.5 | 1.52542/55.78 |  |
| 3 | 5.9753 | 1.2 | air |  |
| 4 | infinity | 1 | air | stop |
| 5 | infinity | 18.3846 | gradient 1 |  |
| 6 | infinity | 4 | air |  |
| 7 | infinity | 3.5 | air |  |
| 8 | infinity | 0.75 | 1.48749/70.21 |  |
| 9 | infinity | 1.1489 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.6 | -5E-03 | 1.2259E-06 |
| 1 | 0.4861 | 1.60677 | -5.0083E-03 | 1.2259E-06 |
| 1 | 0.6563 | 1.5971 | -4.9964E-03 | 1.2259E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.18 | mm | 0.0207 | printed | heading of embodiment 47 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints N40 of the C line as 2.2259e-06. The other lines, which all have the same value,
  asks for 1.2259e-06, so this is taken for a misprint and corrected here.
- The patent prints the radii behind the reflecting surface with the sign that follows the light
  after the reflection. The table here is unfolded, so surface 3 is given the other sign. Only then
  do the printed focal length and image distance follow.
- The reflecting surface is drawn as a plane inside the unfolded path. It has no effect on the focal
  length or the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
