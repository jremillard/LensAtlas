# Camera lens, 12 elements, 100 mm, f/2

- lens: US4934797A/example-2
- source: US4934797A
- example: Example 2, in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 2
- half_field_deg: 42.1
- magnification: -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Wide-angle lens system of a
retrofocus type". It has 12 elements and one aspheric surface. The focal length is 100 mm at f/2,
with a half field of 42.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 938.816 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1158.002 | 13.04 | 1.6968 / 55.5 | element 1 |
| 2 | -12118.576 | 0.41 | air |  |
| 3 | 284.413 | 7.13 | 1.8061 / 40.9 | element 2 |
| 4 | 88.912 | 29.75 | air |  |
| 5 | 679.762 | 13.51 | 1.7495 / 35.3 | element 3 |
| 6 | -679.762 | 16.22 | air |  |
| 7 | 272.15 | 5.3 | 1.6968 / 55.5 | element 4 |
| 8 | 85.614 | 28.32 | air |  |
| 9 | 146.287 | 40.75 | 1.80518 / 25.4 | element 5 |
| 10 | -529.806 | 10.19 | air |  |
| 11 | -639.188 | 10.19 | 1.69895 / 30.1 | element 6 |
| 12 | 72.738 | 35.32 | 1.8061 / 40.9 | element 7 |
| 13 | -115.808 | 11.7 | air |  |
| 14 | -111.446 | 0.41 | 1.52 / 50.8 | element 8, asphere |
| 15 | -111.446 | 8.15 | 1.78472 / 25.7 | element 9 |
| 16 | 214.278 | 12.91 | air |  |
| 17 | -267.373 | 6.11 | 1.80518 / 25.4 | element 10 |
| 18 | 433.485 | 24.32 | 1.7725 / 49.6 | element 11 |
| 19 | -111.879 | 0.41 | air |  |
| 20 | -268.509 | 19 | 1.6968 / 55.5 | element 12 |
| 21 | -100.159 | 159.648 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 14 | 0 | -8.22E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 149.55 | mm | 0.598 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1, like the distance of the image.
