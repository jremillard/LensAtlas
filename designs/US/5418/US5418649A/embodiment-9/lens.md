# Endoscope objective, 3 elements, 1 mm, f/2.03

- lens: US5418649A/embodiment-9
- source: US5418649A
- example: Embodiment 9, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.03
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/2.03,
with a half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 13.0776 from surface 1.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3632 | 1.51633 / 64.15 | element 1 |
| 2 | 1.0177 | 0.5057 | air |  |
| 3 | infinity | 2.3976 | 1.8061 / 40.95 |  |
| 4 | infinity | 0.7847 | air | stop |
| 5 | 12.098 | 0.6285 | 1.56384 / 60.69 | element 2 |
| 6 | -1.7737 | 0.2616 | air | conic |
| 7 | 2.2315 | 3.8424 | 1.56873 / 63.16 | element 3 |
| 8 | infinity | 0.006503 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 6 | -0.9208 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 9 in text.md |
| ih | image height of the chief ray, magnitude | 40.0 deg | 0.6539 | mm | 0.0131 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
