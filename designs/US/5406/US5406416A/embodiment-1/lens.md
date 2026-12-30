# Zoom lens, 11 elements, 28.8 to 82.5 mm, f/3.4 to 8.2

- lens: US5406416A/embodiment-1
- source: US5406416A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 82.5
- f_number: 3.4 to 8.2
- half_field_deg: 37.5 to 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wideangle-range-covering zoom lens". It has 11
elements and one aspheric surface. The focal length is 28.8 to 82.5 mm at f/3.4 to 8.2, with a half
field of 37.5 to 14.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.4 | 37.5 | 11.3636 | 0.9921 | 10.9028 | 9.698551 |
| 2 | 50 | 5.3 | 23.3 | 5.3643 | 6.9914 | 4.3844 | 29.689988 |
| 3 | 82.5 | 8.2 | 14.6 | 1.3643 | 10.9914 | 0.3685 | 59.716792 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.5677 | 1.5 | 1.80411 / 46.54 | element 1 |
| 2 | 12.1148 | 3.2 | air |  |
| 3 | 14.4438 | 2.4 | 1.80518 / 25.35 | element 2, asphere |
| 4 | 21.859 | d4 | air |  |
| 5 | 143.421 | 1.4 | 1.79668 / 45.37 | element 3 |
| 6 | -83.1373 | 0.1 | air |  |
| 7 | 14.4316 | 2.4 | 1.65844 / 50.84 | element 4 |
| 8 | 63.7974 | 1 | 1.80518 / 25.41 | element 5 |
| 9 | 14.4998 | 2 | air |  |
| 10 | -15.5241 | 1.3 | 1.62041 / 60.14 | element 6 |
| 11 | -13.8603 | d11 | air |  |
| 12 | infinity | 2.1 | air | stop |
| 13 | 47.9343 | 3.3 | 1.54739 / 53.48 | element 7 |
| 14 | -8.3348 | 1 | 1.80384 / 33.89 | element 8 |
| 15 | -14.0449 | 1.1 | air |  |
| 16 | -8.6868 | 1.6 | 1.74443 / 49.52 | element 9 |
| 17 | -9.3679 | d17 | air |  |
| 18 | -24.8342 | 2 | 1.80518 / 25.41 | element 10 |
| 19 | -16.6686 | 4 | air |  |
| 20 | -14.6764 | 1.2 | 1.84042 / 43.35 | element 11 |
| 21 | -426.1521 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -3.754E-06 | -3.064E-08 | -3.25E-10 | 6.231E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 82.5 | mm | 0.33 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms belong to surface 3 ("Third Plane" in the patent). This file had them on
  surface 1 before. The patent prints κ = 1 in a formula with the root of 1 - κ c²y², which is K =
  0.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
