# Endoscope objective, 4 elements, 1 mm, f/4.25

- lens: US5175650A/embodiment-16
- source: US5175650A
- example: Embodiment 16, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.25
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/4.25, with a
half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.086 | 0.6742 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.7395 | 0.8285 | air |  |
| 3 | infinity | 0.8699 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.2611 | air | stop |
| 5 | -29.506 | 1.3439 | 1.72916 / 54.68 | element 2 |
| 6 | -1.7847 | 0.181 | air | asphere |
| 7 | infinity | 1.3484 | 1.52 / 74 |  |
| 8 | infinity | 0.7682 | air |  |
| 9 | 3.8053 | 1.6352 | 1.60311 / 60.7 | element 3 |
| 10 | -1.6747 | 0.3262 | 1.84666 / 23.78 | element 4 |
| 11 | -3.2953 | 0.5655 | air |  |
| 12 | infinity | 2.1748 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.041815 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.4264E-02 | -8.3617E-04 |
| 6 | 0 | 1.4631E-02 | -7.2865E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
