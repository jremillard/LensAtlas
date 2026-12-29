# Endoscope objective, 6 elements, 1 mm, f/7.15

- lens: US5005957A/embodiment-4
- source: US5005957A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.15
- half_field_deg: 35.07
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/7.15, with a
half field of 35.07 degrees.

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
- Half field: 35.07 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2324 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1162 | air |  |
| 3 | 2.7796 | 0.5035 | 1.78472 / 25.71 | element 1, asphere |
| 4 | 0.4416 | 0.2324 | air |  |
| 5 | infinity | 1.2018 | 1.8061 / 40.95 |  |
| 6 | infinity | 1.8199 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.3028 | 0.1743 | air |  |
| 8 | 2.8753 | 1.075 | 1.60311 / 60.7 | element 3 |
| 9 | -1.0855 | 0.2324 | 1.84666 / 23.78 | element 4 |
| 10 | -3.0961 | 0.2906 | air |  |
| 11 | -0.985 | 0.3487 | 1.84666 / 23.78 | element 5 |
| 12 | -9.365 | 0.1569 | air |  |
| 13 | 2.7196 | 0.6334 | 1.6516 / 58.67 | element 6 |
| 14 | -2.7196 | 1.445043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.4395E-01 | -6.2561E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 35.07 deg | 0.67 | mm | 0.0134 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
