# Endoscope objective, 6 elements, 1 mm, f/6.98

- lens: US5424877A/embodiment-18
- source: US5424877A
- example: Embodiment 18, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/6.98.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3079 | 1.7682 / 71.79 | element 1 |
| 2 | 1.2652 | 0.4803 | air |  |
| 3 | 2.9281 | 0.2463 | 1.78472 / 25.71 | element 2, asphere |
| 4 | 0.8223 | 0.385 | air |  |
| 5 | infinity | 1.8679 | 1.7725 / 49.66 |  |
| 6 | infinity | 4.1626 | 1.7725 / 49.66 | element 3, stop |
| 7 | -3.2354 | 1.6265 | air |  |
| 8 | 4.9708 | 1.8256 | 1.51633 / 64.15 | element 4 |
| 9 | -3.9488 | 1.2017 | 1.84666 / 23.78 | element 5 |
| 10 | 23.4199 | 1.6019 | 1.56384 / 60.69 | element 6 |
| 11 | -4.3643 | 5.178157 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 1.7506E-01 | -2.7795E-03 | 0 |
| 11 | -2.285 | 3.7047E-03 | -1.3122E-03 | -2.7698E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Look again: with the numbers of this file the picture is not sharp, also on the axis. A number in
  the patent is probably misprinted. No single change is proven, so nothing was changed.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
