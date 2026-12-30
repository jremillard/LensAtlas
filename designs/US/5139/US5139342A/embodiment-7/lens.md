# Camera lens, 4 elements, 50 mm, f/2.8

- lens: US5139342A/embodiment-7
- source: US5139342A
- example: Embodiment 7, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 50
- f_number: 2.8
- half_field_deg: 22.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system". It has 4
elements and one aspheric surface. The focal length is 50 mm at f/2.8, with a half field of 22.9
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.9 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.9958 | 8 | 1.883 / 40.78 | element 1 |
| 2 | -76.4435 | 5.3353 | 1.58362 / 30.37 | element 2 |
| 3 | 38.9072 | 4 | air |  |
| 4 | infinity | 3 | air | stop |
| 5 | -19.8613 | 4 | 1.5927 / 35.29 | element 3 |
| 6 | 34.9629 | 9.5155 | 1.7865 / 50 | element 4 |
| 7 | -24.6897 | 39.222729 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 7 | 0 | 1.0173E-05 | 2.1242E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 50 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| ih | image height of the chief ray, magnitude | 22.9 deg | 21.6 | mm | 0.432 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
