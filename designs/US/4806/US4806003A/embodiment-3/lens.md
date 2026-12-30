# Camera lens, 9 elements, 100 mm, f/1.45

- lens: US4806003A/embodiment-3
- source: US4806003A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.45
- half_field_deg: 32
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Minolta Camera Kabushiki Kaisha from the patent "Inverted-telephoto type wide
angle lens system". It has 9 elements and one aspheric surface. The focal length is 100 mm at
f/1.45, with a half field of 32 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.817 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 565.058 | 5.634 | 1.61762 / 52.7 | element 1 |
| 2 | 85.879 | 29.577 | air |  |
| 3 | -392.509 | 5.634 | 1.6335 / 51.93 | element 2 |
| 4 | 153.619 | 9.589 | air |  |
| 5 | 141.891 | 17.746 | 1.7425 / 52.51 | element 3 |
| 6 | -232.814 | 22.535 | air |  |
| 7 | 123.233 | 15.775 | 1.7545 / 51.57 | element 4 |
| 8 | 1038.184 | 0.563 | air |  |
| 9 | 128.283 | 30.986 | 1.762 / 40.36 | element 5 |
| 10 | 86.648 | 33.803 | air |  |
| 11 | -56.441 | 5.634 | 1.7552 / 27.51 | element 6 |
| 12 | 137.167 | 18.31 | 1.72 / 50.31 | element 7 |
| 13 | -92.695 | 0.563 | air |  |
| 14 | -408.951 | 9.859 | 1.713 / 53.93 | element 8 |
| 15 | -200.031 | 0.563 | air | asphere |
| 16 | 1017.179 | 17.746 | 1.713 / 53.93 | element 9 |
| 17 | -101.397 | 105.776515 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 15 | 0 | 1.0748E-06 | 2.4735E-07 | 3.292E-11 | -3.7519E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text puts it between the second and the third lens group, without a distance. The
  middle of the space is taken.
