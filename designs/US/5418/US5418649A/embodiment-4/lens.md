# Endoscope objective, 3 elements, 1 mm, f/2.01

- lens: US5418649A/embodiment-4
- source: US5418649A
- example: Embodiment 4, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.01
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/2.01,
with a half field of 70 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 23.3877 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 70.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4548 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7923 | 0.8152 | air |  |
| 3 | infinity | 0.039 | air | stop |
| 4 | 6.9121 | 1.5708 | 1.56384 / 60.69 | element 2 |
| 5 | -1.1668 | 0.2643 | air | conic |
| 6 | 2.15 | 3.1219 | 1.56873 / 63.16 | element 3 |
| 7 | infinity | 0.008282 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -0.773 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| ih | image height of the chief ray, magnitude | 70.0 deg | 0.9745 | mm | 0.0195 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
