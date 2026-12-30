# Endoscope objective, 2 elements, 0.262 mm, f/3.51

- lens: US10782511B2/example-6
- source: US10782511B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.262
- f_number: 3.51
- half_field_deg: 58.4
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, endoscope,
and endoscope system". It has 2 elements with spherical surfaces only. The focal length is 0.262 mm
at f/3.51, with a half field of 58.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 20 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 58.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.7682 / 71.79 | element 1 |
| 2 | 0.3 | 0.1 | air |  |
| 3 | infinity | 0.03 | air | flare stop |
| 4 | infinity | 0.3 | 1.521 / 65.13 |  |
| 5 | infinity | 0.01 | air |  |
| 6 | infinity | 0.02 | air | stop |
| 7 | 0.7186 | 0.4 | 1.6779 / 54.89 | element 2, conic |
| 8 | -0.3103 | 0.1558 | air | conic |
| 9 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 10 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 11 | infinity | -0.000019 | air | to the image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 7 | -26.3142 |
| 8 | -0.9003 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.262 | mm | 0.006 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the text gives a full field of 116.8 degrees and an image height of 0.242 mm.
