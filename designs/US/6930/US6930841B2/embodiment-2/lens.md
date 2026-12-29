# Miniature camera lens, 3 elements, 3.9 mm, f/4

- lens: US6930841B2/embodiment-2
- source: US6930841B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.9
- f_number: 4
- half_field_deg: 31.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Fujinon Corporation from the patent "Single focus lens". It has 3
elements and 4 aspheric surfaces. The focal length is 3.9 mm at f/4, with a half field of 31.45
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: 0.475 behind surface 2, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.8488 | 1.4 | 1.755 / 52.3 | element 1 |
| 2 | infinity | 0.95 | air |  |
| 3 | -1.2963 | 0.95 | 1.50869 / 56 | element 2, asphere |
| 4 | -1.2674 | 0.1 | air | asphere |
| 5 | 2.3167 | 0.9 | 1.50869 / 56 | element 3, asphere |
| 6 | 2.5822 | 1.76 | air | asphere |
| 7 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 8 | infinity | 0.004453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | -6.2422 | 0 | -2.5359E-01 | 0 | 1.3639E-01 | 0 | 9.1987E-03 | 0 |
| 4 | -3.0855 | 0 | -1.8248E-01 | 0 | 1.0853E-01 | 0 | -6.3243E-02 | 0 |
| 5 | -9.7908 | -3.7537E-04 | 1.7103E-02 | -3.5433E-02 | 1.0342E-02 | 1.1794E-02 | -3.443E-03 | -3.2831E-03 |
| 6 | -10.2172 | 4.3276E-02 | -1.3535E-01 | 2.6563E-02 | 3.7721E-02 | -1.4707E-02 | -7.1996E-03 | 5.8518E-03 |

| surface | A10 |
|---|---|
| 3 | 5.9263E-03 |
| 4 | 1.6721E-02 |
| 5 | 1.1883E-03 |
| 6 | -1.087E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the first and the second lens.
