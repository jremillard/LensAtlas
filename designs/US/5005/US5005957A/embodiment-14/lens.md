# Endoscope objective, 6 elements, 1 mm, f/6.56

- lens: US5005957A/embodiment-14
- source: US5005957A
- example: Embodiment 14, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.56
- half_field_deg: 37.38
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/6.56, with a
half field of 37.38 degrees.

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
- Half field: 37.385 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1638 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1092 | air |  |
| 3 | 3.8668 | 0.2731 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.426 | 0.2185 | air |  |
| 5 | infinity | 0.8806 | 1.8061 / 40.95 |  |
| 6 | infinity | 1.9593 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.7675 | 0.1638 | air |  |
| 8 | 2.7768 | 1.0923 | 1.60311 / 60.7 | element 3 |
| 9 | -0.965 | 0.2185 | 1.84666 / 23.78 | element 4 |
| 10 | -1.5214 | 0.9508 | air |  |
| 11 | -0.5796 | 0.3277 | 1.78472 / 25.77 | element 5 |
| 12 | infinity | 0.6881 | 1.6968 / 55.52 | element 6 |
| 13 | -1.0103 | 1.233874 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.5361E-01 | 4.9078E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 14 in text.md |
| ih | image height of the chief ray, magnitude | 37.385 deg | 0.6718 | mm | 0.0134 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
