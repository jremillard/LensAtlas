# Camera lens, 6 elements, 35 mm, f/2

- lens: US6384987B1/embodiment-4
- source: US6384987B1
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 2
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system". It
has 6 elements and one aspheric surface. The focal length is 35 mm at f/2, with a half field of 32.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.963 | 1.5 | 1.51823 / 59 | element 1 |
| 2 | 18.423 | 14.678 | air |  |
| 3 | 28.642 | 8.4 | 1.7725 / 49.6 | element 2 |
| 4 | -28.642 | 1.4 | 1.60342 / 38 | element 3 |
| 5 | -381.09 | 5.429 | air |  |
| 6 | infinity | 7.519 | air | stop in the patent, stop |
| 7 | -17.426 | 1.379 | 1.80518 / 25.4 | 6 in the patent, element 4 |
| 8 | -150.39 | 0.418 | air | 7 in the patent |
| 9 | -74.06 | 4.4 | 1.804 / 46.6 | 8 in the patent, element 5 |
| 10 | -21.222 | 0.1 | air | 9 in the patent |
| 11 | -216.808 | 3.1 | 1.6691 / 55.4 | 10 in the patent, element 6, asphere |
| 12 | -35.52 | 37.924421 | air | 11 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | -1.172E-05 | -5.051E-09 | -7.061E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.93 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
