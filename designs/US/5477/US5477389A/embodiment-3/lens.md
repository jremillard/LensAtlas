# Wide-angle lens, 8 elements, 3.8 mm, f/0.82

- lens: US5477389A/embodiment-3
- source: US5477389A
- example: Embodiment 3, in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.8
- f_number: 0.82
- half_field_deg: 58.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Fast ultra-wide angle lens
system". It has 8 elements and one aspheric surface. The focal length is 3.8 mm at f/0.82, with a
half field of 58.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 7.5 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.228 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 8.908 | 4.58 | air |  |
| 3 | 40.882 | 1.81 | 1.83481 / 42.7 | element 2 |
| 4 | 9.658 | 3.06 | air |  |
| 5 | -28.84 | 1.11 | 1.7859 / 44.2 | element 3 |
| 6 | 11.789 | 6.85 | 1.84666 / 23.9 | element 4 |
| 7 | -25.73 | 15 | air |  |
| 8 | -48.379 | 5.15 | 1.6691 / 55.4 | element 5, asphere |
| 9 | -12.528 | 0.1 | air |  |
| 10 | 98.265 | 1.5 | 1.84666 / 23.9 | element 6 |
| 11 | 11.475 | 8.9 | 1.6968 / 55.5 | element 7 |
| 12 | -32.134 | 3.24 | air |  |
| 13 | 72.065 | 4.81 | 1.804 / 46.6 | element 8 |
| 14 | -22.404 | 5.84 | air |  |
| 15 | infinity | 6 | 1.49782 / 66.8 |  |
| 16 | infinity | 0.001101 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.7567E-04 | -2.7089E-07 | 2.3902E-09 | -4.5358E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the front and the rear lens group.
