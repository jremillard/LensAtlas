# Endoscope objective, 6 elements, 1 mm, f/5.96

- lens: US5005957A/embodiment-13
- source: US5005957A
- example: Embodiment 13, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.96
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/5.96, with a
half field of 36.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18.1269 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2417 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1208 | air |  |
| 3 | 1.7634 | 0.3021 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.4713 | 0.2417 | air |  |
| 5 | infinity | 0.8472 | 1.8061 / 40.95 |  |
| 6 | infinity | 2.2948 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.5109 | 0.1813 | air |  |
| 8 | 4.3329 | 1.1178 | 1.60311 / 60.7 | element 3 |
| 9 | -1.2674 | 0.2417 | 1.84666 / 23.78 | element 4 |
| 10 | -1.8784 | 0.3021 | air |  |
| 11 | -1.227 | 0.3625 | 1.84666 / 23.78 | element 5 |
| 12 | -5.7567 | 0.1631 | air |  |
| 13 | 6.2536 | 0.6586 | 1.6516 / 58.52 | element 6 |
| 14 | -3.4067 | 1.429553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.7732E-01 | -5.147E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Image height at the edge of the field: 0.7432.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
