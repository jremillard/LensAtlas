# Endoscope objective, 4 elements, 1 mm, f/2.03

- lens: US5418649A/embodiment-8
- source: US5418649A
- example: Embodiment 8, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.03
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 4 elements with spherical surfaces only. The focal length is 1 mm at f/2.03,
with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.1057 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4104 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7121 | 0.7354 | air |  |
| 3 | infinity | 0.0352 | air | stop |
| 4 | 4.2851 | 1.4181 | 1.56384 / 60.69 | element 2 |
| 5 | -1.1 | 0.6625 | air | conic |
| 6 | 1.7699 | 1.667 | 1.56873 / 63.16 | element 3 |
| 7 | -2.4975 | 1.0989 | 1.84666 / 23.78 | element 4 |
| 8 | infinity | 0.007346 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -0.759 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 8 in text.md |
| ih | image height of the chief ray, magnitude | 60.0 deg | 0.8794 | mm | 0.0176 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
