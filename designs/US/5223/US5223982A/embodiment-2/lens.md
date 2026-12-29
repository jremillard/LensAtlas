# Endoscope objective, 3 elements, 1 mm, f/2.65

- lens: US5223982A/embodiment-2
- source: US5223982A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.65
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.65.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.2069 | 0.5172 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.8655 | 0.8655 | air |  |
| 3 | infinity | 0.005 | air | stop |
| 4 | 4.2005 | 2.0518 | 1.72916 / 54.68 | element 2 |
| 5 | -1.7829 | 0.2586 | air |  |
| 6 | 1.6724 | 2.7953 | 1.51633 / 64.15 | element 3, asphere |
| 7 | infinity | -0.060699 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -2.9785E-03 | -1.9872E-03 |
| 6 | 0 | -5.7663E-03 | -8.8319E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
