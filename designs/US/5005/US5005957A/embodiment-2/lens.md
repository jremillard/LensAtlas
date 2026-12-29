# Endoscope objective, 6 elements, 1 mm, f/6.08

- lens: US5005957A/embodiment-2
- source: US5005957A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.08
- half_field_deg: 34.98
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/6.08, with a
half field of 34.98 degrees.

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
- Half field: 34.985 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2305 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1153 | air |  |
| 3 | 2.1028 | 0.2882 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.4496 | 0.2305 | air |  |
| 5 | infinity | 0.7927 | 1.8061 / 40.95 |  |
| 6 | infinity | 2.2044 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.2922 | 0.1729 | air |  |
| 8 | 2.8519 | 1.0663 | 1.60311 / 60.7 | element 3 |
| 9 | -1.0767 | 0.2305 | 1.84666 / 23.78 | element 4 |
| 10 | -3.0726 | 0.2882 | air |  |
| 11 | -0.9798 | 0.3458 | 1.84666 / 23.78 | element 5 |
| 12 | -9.2888 | 0.1556 | air |  |
| 13 | 2.6974 | 0.6282 | 1.6516 / 58.52 | element 6 |
| 14 | -2.6974 | 1.343054 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.0175E-01 | -6.5172E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| ih | image height of the chief ray, magnitude | 34.985 deg | 0.6686 | mm | 0.0134 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
