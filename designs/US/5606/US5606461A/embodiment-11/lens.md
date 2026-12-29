# Camera lens, 3 elements, 100 mm, f/4.5

- lens: US5606461A/embodiment-11
- source: US5606461A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 35.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Behind stop triplet lens". It has 3 elements and
one aspheric surface. The focal length is 100 mm at f/4.5, with a half field of 35.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.5023 | 10.5691 | 1.6779 / 50.74 | element 1 |
| 2 | 69.3035 | 2.8455 | air |  |
| 3 | -115.7667 | 3.6585 | 1.58518 / 30.24 | element 2, asphere |
| 4 | 24.1409 | 4.065 | air |  |
| 5 | 47.1131 | 6.0976 | 1.5357 / 40.58 | element 3 |
| 6 | -57.8638 | 3.6586 | air |  |
| 7 | infinity | 74.7768 | air | stop, to the image |

Materials are index / Abbe number.

| surface | K | A8 |
|---|---|---|
| 3 | -7.486 | 3.773E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 11 in text.md |
| bf | paraxial focus from the last surface with power |  | 78.436 | mm | 0.314 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
