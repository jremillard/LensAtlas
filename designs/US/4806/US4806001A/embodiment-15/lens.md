# Endoscope objective, 6 elements, 1 mm, f/3

- lens: US4806001A/embodiment-15
- source: US4806001A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 60.03
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for an endoscope". It
has 6 elements and one aspheric surface. The focal length is 1 mm at f/3, with a half field of 60.03
degrees.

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
- Half field: 60.035 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.3333 | 0.3818 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.8893 | 1.8084 | air |  |
| 3 | 1.859 | 0.9825 | 1.713 / 53.84 | element 2 |
| 4 | -3.8279 | 0.0042 | air |  |
| 5 | infinity | 0.0767 | air | stop |
| 6 | 2.725 | 0.7392 | 1.51633 / 64.15 | element 3 |
| 7 | -0.7605 | 0.3054 | 1.80518 / 25.43 | element 4 |
| 8 | -1.3061 | 0.3156 | air |  |
| 9 | -1.0055 | 0.229 | 1.72825 / 28.46 | element 5 |
| 10 | -2.263 | 0.0552 | air |  |
| 11 | 7.1359 | 0.5346 | 1.51633 / 64.15 | element 6 |
| 12 | -8.5566 | 0.7636 | air |  |
| 13 | infinity | 0.3818 | 1.51633 / 64.15 |  |
| 14 | infinity | -0.095966 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 1 | -1 | 1.5726E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints IH = 2.4366 for the height of the image. This must be a misprint: the calculated
  height at 60.035 degrees is 1.088 for an object at infinity and 1.124 for one 10 mm away.
- The patent calls surfaces 2 and 12 aspheric too, but prints only P = 1 for them, which is a
  sphere.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
