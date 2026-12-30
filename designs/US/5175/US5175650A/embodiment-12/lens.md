# Endoscope objective, 4 elements, 1 mm, f/3.89

- lens: US5175650A/embodiment-12
- source: US5175650A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.89
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.89, with a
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
| 1 | 21.4252 | 0.6582 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7634 | 0.5806 | air |  |
| 3 | infinity | 1.3603 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.2327 | air | stop |
| 5 | -1.8851 | 1.2486 | 1.883 / 40.78 | element 2 |
| 6 | -1.9074 | 0.1586 | air |  |
| 7 | 3.3202 | 0.3151 | 1.84666 / 23.78 | element 3, asphere |
| 8 | 2.0796 | 1.7611 | 1.58913 / 60.97 | element 4 |
| 9 | -2.2592 | 0.2194 | air |  |
| 10 | infinity | 0.7679 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.6582 | air |  |
| 12 | infinity | 2.1426 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.018527 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 2.276E-02 | -7.1077E-04 |
| 7 | 0 | -2.0373E-02 | 1.5996E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
