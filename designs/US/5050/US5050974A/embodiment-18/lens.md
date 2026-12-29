# Endoscope objective, 7 elements, 1 mm, f/3.94

- lens: US5050974A/embodiment-18
- source: US5050974A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.94
- half_field_deg: 59.72
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes".
It has 7 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.94, with a half field of
59.72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.718 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.185 | 0.3268 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.564 | 0.2418 | air |  |
| 3 | 3.1632 | 0.3464 | 1.84666 / 23.78 | element 2 |
| 4 | -1.2492 | 0.0654 | air |  |
| 5 | infinity | 0.0654 | air | stop |
| 6 | -1.1727 | 0.1961 | 1.80518 / 25.43 | element 3 |
| 7 | 1.9701 | 0.6863 | 1.51633 / 64.15 | element 4 |
| 8 | -0.8505 | 0.0654 | air |  |
| 9 | 6.8599 | 0.1669 | 1.84666 / 23.78 | element 5 |
| 10 | 1.9087 | 0.8824 | 1.51633 / 64.15 | element 6 |
| 11 | -1.6859 | 0.1373 | air |  |
| 12 | infinity | 0.2614 | 1.51633 / 64.15 |  |
| 13 | infinity | 0.4575 | 1.52 / 74 |  |
| 14 | infinity | 0.2614 | 1.51633 / 64.15 |  |
| 15 | infinity | 0.2553 | air |  |
| 16 | 2.368 | 0.7516 | 1.51633 / 64.15 | element 7 |
| 17 | -23.8332 | 0.3154 | air | asphere |
| 18 | infinity | 1.2222 | 1.54869 / 45.55 |  |
| 19 | infinity | 0.2614 | 1.51633 / 64.15 |  |
| 20 | infinity | -0.143185 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.725E-02 | 3.8296E-03 | -7.4369E-03 |
| 17 | 0 | 2.5928E-02 | 3.2364E-03 | -8.3863E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |
| ih | image height of the chief ray, magnitude | 59.718 deg | 1.0784 | mm | 0.0216 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 0.975759). The
  patent means something else, or the number was misread.
