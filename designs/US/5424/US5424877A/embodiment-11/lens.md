# Endoscope objective, 6 elements, 1 mm, f/6.84

- lens: US5424877A/embodiment-11
- source: US5424877A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.84
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Observation optical system for
endoscopes". It has 6 elements and 2 aspheric surfaces. The focal length is 1 mm at f/6.84.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 10.1726 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 1.0173.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2543 | 1.7682 / 71.79 | element 1 |
| 2 | 1.9678 | 0.3967 | air |  |
| 3 | 3.1031 | 0.2035 | 1.78472 / 25.71 | element 2, asphere |
| 4 | 0.6328 | 0.3161 | air |  |
| 5 | infinity | 1.5361 | 1.7725 / 49.66 |  |
| 6 | infinity | 3.4451 | 1.7725 / 49.66 | element 3, stop |
| 7 | -2.5356 | 1.3888 | air |  |
| 8 | 4.3532 | 1.302 | 1.51633 / 64.15 | element 4 |
| 9 | -2.3 | 0.8992 | 1.80518 / 25.43 | element 5 |
| 10 | infinity | 1.2544 | 1.56384 / 60.69 | element 6 |
| 11 | -3.7375 | 4.43261 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.5518E-01 | -1.1884E-01 | 0 |
| 11 | -1.2343 | 3.2156E-03 | -1.2975E-03 | -4.3564E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the image distance for the printed object distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
