# Endoscope objective, 6 elements, 1 mm, f/6.06

- lens: US5005957A/embodiment-16
- source: US5005957A
- example: Embodiment 16, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 6.06
- half_field_deg: 46.83
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 6 elements and one aspheric surface. The focal length is 1 mm at f/6.06, with a
half field of 46.83 degrees.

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
- Half field: 46.825 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2486 | 1.769 / 64.15 |  |
| 2 | infinity | 0.1657 | air |  |
| 3 | 3.2886 | 0.4143 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.5513 | 0.3314 | air |  |
| 5 | infinity | 1.3523 | 1.8061 / 40.95 |  |
| 6 | infinity | 2.9559 | 1.8061 / 40.95 | element 2, stop |
| 7 | -1.7553 | 0.2486 | air |  |
| 8 | 76.0049 | 1.2428 | 1.60311 / 60.7 | element 3 |
| 9 | -1.1701 | 0.3314 | 1.84666 / 23.78 | element 4 |
| 10 | -3.0256 | 0.6628 | air |  |
| 11 | -10.0965 | 0.4971 | 1.78472 / 25.68 | element 5 |
| 12 | infinity | 1.0439 | 1.6968 / 55.52 | element 6 |
| 13 | -5.9017 | 1.92176 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.0046E-01 | 6.8773E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |
| ih | image height of the chief ray, magnitude | 46.825 deg | 1.0191 | mm | 0.0204 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
