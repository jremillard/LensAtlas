# Photographic lens, 8 elements, 3.8 mm, f/0.82

- lens: US5477389A/embodiment-1
- source: US5477389A
- example: Embodiment 1 in text.md
- type: photographic lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 0.82
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: AI

## Description

A photographic lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast ultra-wide angle
lens system". It has 8 elements and 1 aspheric surface. The focal length is 3.8 mm at f/0.82, with a
half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.405 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.181 | 2.26 | 1.7725 / 49.6 | element 1 |
| 2 | 8.264 | 4.27 | air |  |
| 3 | 44.052 | 1.5 | 1.83481 / 42.7 | element 2 |
| 4 | 9.92 | 2.8 | air |  |
| 5 | -30.455 | 1.1 | 1.82333 / 37.7 | element 3 |
| 6 | 9.216 | 6.34 | 1.84666 / 23.9 | element 4 |
| 7 | -18.87 | 12.81 | air |  |
| 8 | 285.71 | 6.86 | 1.71162 / 51.4 | element 5 |
| 9 | -24.205 | 0.1 | air |  |
| 10 | 85.555 | 1.5 | 1.84666 / 23.9 | element 6 |
| 11 | 9.889 | 8.48 | 1.65983 / 57.2 | element 7 |
| 12 | -61.772 | 1.58 | air |  |
| 13 | 17.22 | 9.39 | 1.7432 / 49.3 | element 8, asphere |
| 14 | -24.924 | 5 | air |  |
| 15 | infinity | 6 | 1.49782 / 66.8 | filter or cover plate |
| 16 | infinity | -0.0002110753 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.9541E-05 | -2.59E-09 | -2.353E-09 | 2.0854E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.0152 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 0 | mm | 0.01 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints index and Abbe number of the second lens one line too early, at surface 2. Taken
  for the lens between surfaces 3 and 4, as in the other embodiments: with it the focal length of
  3.80 mm of the other embodiments follows and the image falls on the last surface, as printed (F_B
  = d14 + d15 in glass).
- The text does not print the focal length of this embodiment. 3.80 mm is that of embodiment 2.
- The table was read by an AI from the text of the patent and traced before it was taken.
