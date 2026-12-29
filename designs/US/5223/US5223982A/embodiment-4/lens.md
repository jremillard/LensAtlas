# Endoscope objective, 4 elements, 1 mm, f/2.73

- lens: US5223982A/embodiment-4
- source: US5223982A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.73
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.73.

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
| 1 | 77.6398 | 0.4659 | 1.51633 / 64.15 | element 1, asphere |
| 2 | 0.7329 | 0.7749 | air |  |
| 3 | infinity | 0.0009 | air | stop |
| 4 | 3.5652 | 1.7364 | 1.72916 / 54.68 | element 2 |
| 5 | -1.5637 | 0.3882 | air |  |
| 6 | 1.4869 | 1.5528 | 1.51633 / 64.15 | element 3, asphere |
| 7 | -1.7081 | 0.7764 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | 0.162894 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -5.0268E-03 | -4.1347E-03 | 0 | 0 |
| 6 | 0 | -9.858E-02 | 2.733E-02 | 7.3187E-02 | -5.3649E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
