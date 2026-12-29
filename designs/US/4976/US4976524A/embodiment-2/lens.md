# Endoscope objective, 7 elements, 4.052 mm, f/5

- lens: US4976524A/embodiment-2
- source: US4976524A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.052
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes
to be used for observing the interior of pipes". It has 7 elements and 3 aspheric surfaces. The
focal length is 4.052 mm at f/5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.0001 | 7.585 | air | asphere |
| 2 | 11.2566 | 0.7 | 1.883 / 40.78 | element 1, asphere |
| 3 | 3.1139 | 3.6659 | air | asphere |
| 4 | -10.8451 | 3 | 1.697 / 48.51 | element 2 |
| 5 | 5.405 | 3 | 1.6727 / 32.1 | element 3 |
| 6 | -5.405 | 0.5 | air |  |
| 7 | infinity | 1 | 1.51633 / 64.15 | stop |
| 8 | infinity | 1.3 | air |  |
| 9 | 15.344 | 1.4 | 1.53256 / 45.91 | element 4 |
| 10 | -3.59 | 0.5 | 1.84666 / 23.78 | element 5 |
| 11 | -6.018 | 0.1 | air |  |
| 12 | 7.054 | 1.6 | 1.72916 / 54.68 | element 6 |
| 13 | -7.054 | 0.5 | 1.72825 / 28.46 | element 7 |
| 14 | 4.863 | 1.8 | air |  |
| 15 | infinity | 3.5 | 1.54869 / 45.55 |  |
| 16 | infinity | 7.718 | 1.695 / 42.16 |  |
| 17 | infinity | 0.002 | air |  |
| 18 | infinity | 1.082 | 1.695 / 42.16 |  |
| 19 | infinity | -1.357002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 1 | -4.762 | -3.2941E-04 | 9.3942E-06 | -9.8383E-08 | 3.595E-10 |
| 2 | 12.527 | 5.6565E-03 | 1.0635E-04 | -4.5497E-06 | 0 |
| 3 | 1.4332 | 1.8488E-02 | -1.9301E-03 | 8.9778E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.052 | mm | 0.0162 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
