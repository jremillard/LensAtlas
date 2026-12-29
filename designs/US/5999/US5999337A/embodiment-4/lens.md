# Camera lens, 7 elements, 5.46 mm, f/2.8

- lens: US5999337A/embodiment-4
- source: US5999337A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 2.8
- half_field_deg: 33.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Lens system for electronic
photography". It has 7 elements and 1 aspheric surface. The focal length is 5.46 mm at f/2.8, with a
half field of 33.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.515 | 1.2 | 1.6691 / 55.4 | element 1 |
| 2 | 4.483 | 1.63 | air |  |
| 3 | 6.123 | 1.1 | 1.69895 / 30.1 | element 2 |
| 4 | 3.752 | 2.16 | air |  |
| 5 | 11.41 | 2 | 1.84666 / 23.8 | element 3 |
| 6 | 177.69 | 2.07 | air |  |
| 7 | infinity | 3.22 | air | stop in the patent, stop |
| 8 | -18.483 | 2.25 | 1.816 / 46.6 | 7 in the patent, element 4 |
| 9 | -6.8 | 0.1 | air | 8 in the patent |
| 10 | 24.213 | 3.19 | 1.60311 / 60.7 | 9 in the patent, element 5 |
| 11 | -5.249 | 1.2 | 1.84666 / 23.8 | 10 in the patent, element 6 |
| 12 | -30.259 | 0.1 | air | 11 in the patent |
| 13 | 11.37 | 1.9 | 1.804 / 46.6 | 12 in the patent, element 7 |
| 14 | 28.36 | 3.87 | air | 13 in the patent |
| 15 | infinity | 5 | 1.51633 / 64.1 | 14 in the patent |
| 16 | infinity | 0.002671 | air | 15 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 0.00052474 | -0.0000012386 | 0.00000024732 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.17 | mm | 0.0287 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
