# Camera lens, 5 elements, 100 mm, f/2.9

- lens: US5546236A/embodiment-8
- source: US5546236A
- example: Embodiment 8, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.9
- half_field_deg: 32.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Wide-angle photographic lens system". It
has 5 elements and 4 aspheric surfaces. The focal length is 100 mm at f/2.9, with a half field of
32.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.943 | 8.65 | 1.7725 / 49.66 | element 1, asphere |
| 2 | 51.263 | 2.07 | air |  |
| 3 | 107.215 | 2.96 | 1.64769 / 33.8 | element 2 |
| 4 | 23.308 | 3.39 | air | asphere |
| 5 | 38.667 | 5.99 | 1.83481 / 42.72 | element 3 |
| 6 | 978.66 | 2.96 | 1.6727 / 32.1 | element 4 |
| 7 | 59.397 | 4.44 | air | asphere |
| 8 | infinity | 3.1 | air | stop |
| 9 | 2217.578 | 16.76 | 1.7725 / 49.66 | element 5 |
| 10 | -145.025 | 62.158676 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -7.0423E-09 | -6.3984E-11 | 2.6951E-13 | 4.8715E-16 |
| 4 | -0.2459 | 5.0131E-06 | -8.7449E-09 | 9.6677E-11 | -1.38E-13 |
| 7 | 0 | 1.9813E-07 | -5.7451E-10 | -5.2665E-12 | 3.8267E-15 |
| 10 | 0 | 1.3632E-07 | -5.611E-10 | -2.0035E-13 | 1.9542E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 8 in text.md |
| bf | paraxial focus from the last surface of the table |  | 62.16 | mm | 0.249 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
