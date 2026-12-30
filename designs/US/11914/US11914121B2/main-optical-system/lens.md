# Camera lens, 8 elements, 51.46 mm, f/1.45

- lens: US11914121B2/main-optical-system
- source: US11914121B2
- example: Main optical system, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.46
- f_number: 1.45
- half_field_deg: 22.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Reduction optical system and image pickup
apparatus". It has 8 elements and one aspheric surface. The focal length is 51.46 mm at f/1.45, with
a half field of 22.8 degrees.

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
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.741 | 3.92 | 1.7725 / 49.6 | element 1 |
| 2 | -851.47 | 0.15 | air |  |
| 3 | 28.94 | 6.73 | 1.83481 / 42.7 | element 2 |
| 4 | 53.453 | 1.56 | air |  |
| 5 | 81.904 | 3.28 | 1.72047 / 34.7 | element 3 |
| 6 | 18.258 | 7.54 | air |  |
| 7 | infinity | 5.08 | air | stop |
| 8 | -27.317 | 1.39 | 1.738 / 32.3 | element 4 |
| 9 | 29.595 | 8.79 | 1.881 / 40.1 | element 5 |
| 10 | -31.996 | 2.12 | air |  |
| 11 | -21.263 | 2.52 | 1.72047 / 34.7 | element 6 |
| 12 | -82.521 | 0.15 | air |  |
| 13 | 723.827 | 7.1 | 1.59522 / 67.7 | element 7 |
| 14 | -28.93 | 0.15 | air |  |
| 15 | 625.332 | 4.12 | 1.7725 / 49.5 | element 8, asphere |
| 16 | -56.842 | 39.81 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | 0 | -2.77448E-06 | -3.60131E-10 | -1.23803E-11 | 4.76619E-14 | -6.88926E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 51.46 | mm | 0.206 | printed | lens table of Main optical system in text.md |
| bf | paraxial focus from the last surface of the table |  | 39.81 | mm | 0.159 | printed | lens table of Main optical system in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
