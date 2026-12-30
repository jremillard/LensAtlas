# Endoscope objective, 4 elements, 1 mm, f/4.04

- lens: US5175650A/embodiment-15
- source: US5175650A
- example: Embodiment 15, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.04
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/4.04, with a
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
| 1 | 60.9504 | 0.7005 | 1.883 / 40.78 | element 1, asphere |
| 2 | 0.964 | 0.8875 | air |  |
| 3 | infinity | 0.8929 | 1.52287 / 59.89 |  |
| 4 | infinity | 0.2273 | air | stop |
| 5 | 19.0928 | 1.3545 | 1.72916 / 54.68 | element 2 |
| 6 | -2.4303 | 0.0962 | air |  |
| 7 | infinity | 1.3736 | 1.52 / 74 |  |
| 8 | infinity | 0.3336 | air |  |
| 9 | 2.8398 | 1.5085 | 1.60311 / 60.7 | element 3, asphere |
| 10 | -1.6896 | 0.4377 | 1.84666 / 23.78 | element 4 |
| 11 | -3.2673 | 0.7074 | air |  |
| 12 | infinity | 2.2115 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.043412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 1 | 3.9178E-02 | -5.7259E-03 |
| 9 | 1 | -2.5386E-02 | 4.2102E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
