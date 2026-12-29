# Wide-angle lens, 7 elements, 1 mm, f/1.3

- lens: US5861999A/embodiment-4
- source: US5861999A
- example: Embodiment 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 58.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Asahi Seimitsu Kabushiki Kaisha from the patent "Super wide angel lens system
using an aspherical lens". It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at
f/1.3, with a half field of 58.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.94 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17 | 0.5 | 1.7725 / 49.6 | element 1 |
| 2 | 2.016 | 1.793 | air |  |
| 3 | -10.108 | 1.149 | 1.49176 / 57.4 | element 2, asphere |
| 4 | 6.008 | 1.95 | air | asphere |
| 5 | -16.636 | 1.3 | 1.84666 / 23.8 | element 3 |
| 6 | -3.553 | 1.88 | air |  |
| 7 | 95.609 | 0.3 | 1.84666 / 23.8 | element 4 |
| 8 | 2.691 | 2 | 1.51633 / 64.1 | element 5 |
| 9 | -3.867 | 0.03 | air |  |
| 10 | 4.862 | 0.3 | 1.84666 / 23.8 | element 6 |
| 11 | 2.512 | 1.3 | 1.7725 / 49.6 | element 7 |
| 12 | -8.951 | 0 | air |  |
| 13 | infinity | 0.422 | 1.51633 / 64.1 |  |
| 14 | infinity | 2.622 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.881E-02 | -2.711E-02 | 7.969E-03 | -6.118E-04 |
| 4 | 0 | 1.172E-01 | -4.897E-02 | 2.556E-02 | -1.397E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.9 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
