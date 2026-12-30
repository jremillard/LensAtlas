# Endoscope objective, 3 elements, 1.001 mm, f/2.8

- lens: US5223982A/embodiment-12
- source: US5223982A
- example: Embodiment 12, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.001
- f_number: 2.8
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and one aspheric surface. The focal length is 1.001 mm at f/2.8, with
a half field of 50 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.883 / 40.78 | element 1 |
| 2 | 0.9742 | 1.12 | air |  |
| 3 | 1.3171 | 0.7 | 1.883 / 40.78 | element 2 |
| 4 | 3.3918 | 0.24 | air |  |
| 5 | 5.4887 | 0.49 | 1.755 / 52.33 | element 3, asphere |
| 6 | -1.7388 | 0.02 | air |  |
| 7 | infinity | 0.5 | 1.52 / 74 | stop |
| 8 | infinity | 0.02 | air |  |
| 9 | infinity | 0.33 | 1.52287 / 59.89 |  |
| 10 | infinity | 0.75 | air |  |
| 11 | infinity | 0.82 | 1.51633 / 64.15 |  |
| 12 | infinity | -0.077409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0 | -2.2281E-01 | -1.2062E-02 | -5.432E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.001 | mm | 0.006 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
