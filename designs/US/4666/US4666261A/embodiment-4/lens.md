# Projection lens, 4 elements, 160 mm, f/1.25

- lens: US4666261A/embodiment-4
- source: US4666261A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 160
- f_number: 1.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.14

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for a
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 160 mm at
f/1.25, at a magnification of -0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1333.95721 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 850 | 7 | 1.492 / 58.3 | element 1, asphere |
| 2 | infinity | 134 | air |  |
| 3 | 173.009 | 20 | 1.51633 / 64.1 | element 2 |
| 4 | -1000 | 1 | air |  |
| 5 | 1000 | 18 | 1.492 / 58.3 | element 3, asphere |
| 6 | -239.234 | 149 | air |  |
| 7 | -78.626 | 4 | 1.492 / 58.3 | element 4, asphere |
| 8 | infinity | 4.03 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | -0.002826 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.30179 | -5.77403E-08 | -5.72068E-13 | -2.21779E-16 | 6.23715E-21 |
| 5 | -3.93671 | -5.36069E-08 | -1.88414E-12 | 7.85897E-17 | -1.29098E-20 |
| 7 | -0.985658 | -2.49975E-07 | 2.41518E-11 | 1.81392E-16 | 3.99397E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 160 | mm | 0.64 | printed | lens table of Embodiment 4 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.14 |  | 0.005 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance, the distance to the screen, is calculated from the printed magnification. The
  phosphor is then at the inner face of the face plate, the last surface.
