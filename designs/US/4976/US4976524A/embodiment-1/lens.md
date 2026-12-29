# Endoscope objective, 7 elements, 3.812 mm, f/5

- lens: US4976524A/embodiment-1
- source: US4976524A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.812
- f_number: 5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical system for endoscopes
to be used for observing the interior of pipes". It has 7 elements and one aspheric surface. The
focal length is 3.812 mm at f/5.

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
| 1 | infinity | 4.1 | air | asphere |
| 2 | 7.001 | 0.7 | 1.883 / 40.78 | element 1 |
| 3 | 2.166 | 3.36 | air |  |
| 4 | -14.805 | 3 | 1.697 / 48.51 | element 2 |
| 5 | 5.405 | 3 | 1.6727 / 32.1 | element 3 |
| 6 | -5.405 | 0 | air |  |
| 7 | infinity | 0.93 | air | stop |
| 8 | infinity | 0.5 | 1.51633 / 64.15 |  |
| 9 | infinity | 1.2 | air |  |
| 10 | 15.344 | 1.4 | 1.53256 / 45.91 | element 4 |
| 11 | -3.59 | 0.5 | 1.84666 / 23.78 | element 5 |
| 12 | -6.018 | 0.1 | air |  |
| 13 | 7.054 | 1.58 | 1.72916 / 54.68 | element 6 |
| 14 | -7.054 | 0.5 | 1.72825 / 28.46 | element 7 |
| 15 | 4.863 | 1.48 | air |  |
| 16 | infinity | 2.57 | 1.54869 / 45.55 |  |
| 17 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 18 | infinity | 7.718 | 1.695 / 42.16 |  |
| 19 | infinity | -0.271663 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A5 | A7 | A9 |
|---|---|---|---|---|---|
| 1 | -6.2935 | -7.1924E-04 | 1.4507E-05 | -1.2229E-07 | 3.8661E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.812 | mm | 0.0152 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
