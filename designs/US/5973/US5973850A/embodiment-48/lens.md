# Small camera lens with a mirror and one gradient-glass lens, embodiment 48

- lens: US5973850A/embodiment-48
- source: US5973850A
- example: Embodiment 48
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: radial gradient index, model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.0
- f_number: 2.8
- half_field_deg: 21.3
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
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.3 degrees.
- Wavelengths: 0.4861, 0.5876, 0.6563 um. The main one is 0.5876 um.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | air | stop |
| 2 | 33.5152 | 3.2126 | 1.74100/52.65 |  |
| 3 | infinity | 3.5126 | 1.74100/52.65 |  |
| 4 | -9.2424 | 0.4 | air |  |
| 5 | infinity | 5.1185 | gradient 1 |  |
| 6 | infinity | 0.3287 | air |  |
| 7 | infinity | 0.75 | 1.48749/70.21 |  |
| 8 | infinity | 1.1931 | air |  |

Materials are index / Abbe number, or a gradient glass of the table below.

| gradient | wavelength (um) | N0 | N1 | N2 |
|---|---|---|---|---|
| 1 | 0.5876 | 1.67 | -1.528E-02 | 2.8237E-05 |
| 1 | 0.4861 | 1.68042 | -1.5126E-02 | 2.8237E-05 |
| 1 | 0.6563 | 1.66553 | -1.5346E-02 | 2.8237E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.02 | printed | heading of embodiment 48 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the radii behind the reflecting surface with the sign that follows the light
  after the reflection. The table here is unfolded, so surface 4 is given the other sign. Only then
  do the printed focal length and image distance follow.
- The reflecting surface is drawn as a plane inside the unfolded path. It has no effect on the focal
  length or the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
