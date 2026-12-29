# Wide-angle lens, 8 elements, 3.8 mm, f/0.82

- lens: US5477389A/embodiment-4
- source: US5477389A
- example: Embodiment 4, in text.md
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
- Stop: 8.07 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.744 | 2 | 1.7725 / 49.6 | element 1 |
| 2 | 8.885 | 4.4 | air |  |
| 3 | 34.062 | 1.8 | 1.83481 / 42.7 | element 2 |
| 4 | 9.698 | 3.13 | air |  |
| 5 | -25.885 | 1.44 | 1.8044 / 39.6 | element 3 |
| 6 | 11.491 | 6.66 | 1.84666 / 23.9 | element 4 |
| 7 | -24.688 | 16.14 | air |  |
| 8 | -1896.202 | 5.06 | 1.6691 / 55.4 | element 5, asphere |
| 9 | -15.207 | 0.1 | air |  |
| 10 | 159.406 | 1.5 | 1.84666 / 23.9 | element 6 |
| 11 | 12.35 | 8.02 | 1.6968 / 55.5 | element 7 |
| 12 | -35.361 | 2.85 | air |  |
| 13 | 48.044 | 4.96 | 1.7725 / 49.6 | element 8 |
| 14 | -24.043 | 5.94 | air |  |
| 15 | infinity | 6 | 1.49782 / 66.8 |  |
| 16 | infinity | 0.001553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -1.319E-04 | 8.297E-08 | -6.5098E-12 | -1.0199E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.8 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it stands between the front and the rear lens group.
