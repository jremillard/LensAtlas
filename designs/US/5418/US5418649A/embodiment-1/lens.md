# Endoscope objective, 3 elements, 1 mm, f/1.99

- lens: US5418649A/embodiment-1
- source: US5418649A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 1.99
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 3 elements with spherical surfaces only. The focal length is 1 mm at f/1.99,
with a half field of 60 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 21.4231 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4166 | 1.51633 / 64.15 | element 1 |
| 2 | 0.7353 | 0.7457 | air |  |
| 3 | infinity | 0.0357 | air | stop |
| 4 | 5.7842 | 1.438 | 1.56384 / 60.69 | element 2 |
| 5 | -1.0991 | 0.4397 | air | conic |
| 6 | 2.0985 | 2.9356 | 1.56873 / 63.16 | element 3 |
| 7 | infinity | 0.007515 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 5 | -0.7442 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 60.0 deg | 0.8926 | mm | 0.0179 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
