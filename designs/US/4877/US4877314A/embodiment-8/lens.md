# Endoscope objective, 6 elements, 1 mm, f/3.17

- lens: US4877314A/embodiment-8
- source: US4877314A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.17
- half_field_deg: 4.97
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/3.17, with a
half field of 4.97 degrees.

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
- Half field: 4.97 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5304 | 0.0979 | 1.883 / 40.78 | element 1, asphere |
| 2 | infinity | 0.0139 | air |  |
| 3 | infinity | 0.6191 | 1.883 / 40.78 |  |
| 4 | infinity | 0.0093 | air | stop |
| 5 | -0.3808 | 0.0231 | 1.51633 / 64.15 | element 2 |
| 6 | 0.1626 | 0.0293 | air |  |
| 7 | infinity | 0.0386 | 1.883 / 40.78 |  |
| 8 | infinity | 0.2171 | air |  |
| 9 | infinity | 0.1249 | 1.72916 / 54.68 | element 3 |
| 10 | -0.2093 | 0.0409 | 1.84666 / 23.78 | element 4, asphere |
| 11 | -0.3084 | 0.0116 | air |  |
| 12 | 0.4202 | 0.1534 | 1.58913 / 60.97 | element 5 |
| 13 | -0.2367 | 0.0478 | 1.84666 / 23.78 | element 6 |
| 14 | -0.532 | 0.0335 | air |  |
| 15 | infinity | 0.054 | 1.51633 / 64.15 |  |
| 16 | infinity | 0.002361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.0137E-02 | -1.0189E-01 | 1.1959E-01 | -3.974E-01 | 0 | 0 | 0 |
| 10 | 0 | 0 | 0 | 0 | 0 | 6.9975E-04 | -1.3322E-04 | -1.5945E-05 |

| surface | A16 | A18 | A20 |
|---|---|---|---|
| 1 | 0 | 0 | 0 |
| 10 | 8.5493E-08 | -1.655E-07 | 1.6233E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
