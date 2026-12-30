# Endoscope objective, 4 elements, 1 mm, f/4.19

- lens: US5175650A/embodiment-13
- source: US5175650A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4.19
- half_field_deg: 58.7
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/4.19, with a
half field of 58.7 degrees.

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
- Half field: 58.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.9649 | 0.6251 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7064 | 0.5202 | air |  |
| 3 | infinity | 1.3014 | 1.51633 / 64.15 |  |
| 4 | infinity | 0.2287 | air | stop |
| 5 | -4.1941 | 1.1762 | 1.883 / 40.78 | element 2 |
| 6 | -1.8012 | 0.2733 | air | asphere |
| 7 | 3.381 | 0.662 | 1.84666 / 23.78 | element 3 |
| 8 | 1.4568 | 1.7429 | 1.58913 / 60.97 | element 4 |
| 9 | -2.1536 | 0.2084 | air |  |
| 10 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.4 | air |  |
| 12 | infinity | 1.4 | 1.51633 / 64.15 |  |
| 13 | infinity | -0.035247 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | 1.6198E-02 | -1.3555E-04 |
| 6 | 0 | 1.8395E-02 | -5.1972E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
