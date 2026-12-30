# Projection lens, 7 elements, 35 mm, f/4.8

- lens: US5600488A/embodiment-1
- source: US5600488A
- example: Embodiment 1, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35
- f_number: 4.8
- half_field_deg: 40.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Casio Computer Co., Ltd. from the patent "Projection lens assembly and
projector". It has 7 elements and one aspheric surface. The focal length is 35 mm at f/4.8, with a
half field of 40.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.361 | 3.2 | 1.71299 / 53.9 | element 1 |
| 2 | -23.876 | 1.1 | 1.8061 / 40.9 | element 2 |
| 3 | 20.005 | 0.64 | air |  |
| 4 | 44.935 | 1.16 | 1.60342 / 38 | element 3 |
| 5 | -104.45 | 0.5 | air |  |
| 6 | infinity | 5.74 | air | stop in the patent, stop |
| 7 | -243.066 | 6.88 | 1.48749 / 70.2 | 6 in the patent, element 4 |
| 8 | -14.574 | 4.76 | air | 7 in the patent |
| 9 | -13.411 | 1.62 | 1.80518 / 25.4 | 8 in the patent, element 5 |
| 10 | -30.507 | 5.48 | 1.51633 / 64.1 | 9 in the patent, element 6 |
| 11 | -25.342 | 10.61 | air | 10 in the patent |
| 12 | infinity | 1.97 | 1.49176 / 57.4 | 11 in the patent, element 7 |
| 13 | -17.27 | 11.059477 | air | 12 in the patent, asphere, Fresnel surface, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | -1.02 | -4.4464E-06 | 3.8486E-09 | -1.5493E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 13 is an aspheric Fresnel surface in the patent, which this file did not say before: light
  meets it at its vertex plane and is bent as if the surface had the slope of the curve at that
  height. The curve is given by the radius and the aspheric terms.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
