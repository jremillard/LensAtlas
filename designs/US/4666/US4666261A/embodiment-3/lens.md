# Projection lens, 4 elements, 159.97 mm, f/1.25

- lens: US4666261A/embodiment-3
- source: US4666261A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 159.97
- f_number: 1.25
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.14

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for a
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 159.97 mm at
f/1.25, at a magnification of -0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1266.983412 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.492 / 58.3 | element 1 |
| 2 | 800 | 155 | air | asphere |
| 3 | 4411.585 | 28 | 1.51633 / 64.1 | element 2 |
| 4 | -206.29 | 1 | air |  |
| 5 | 147.522 | 27 | 1.492 / 58.3 | element 3, asphere |
| 6 | -2536.109 | 165 | air |  |
| 7 | -91.828 | 4 | 1.492 / 58.3 | element 4, asphere |
| 8 | infinity | 9.97 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | -0.000156 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 1.52483 | 7.11914E-08 | 2.73328E-12 | 8.39494E-17 | 8.82959E-22 |
| 5 | -0.659654 | 1.59387E-08 | 6.75411E-13 | -2.84273E-17 | -7.31435E-22 |
| 7 | -0.375923 | -5.18146E-07 | 3.92901E-10 | -1.26009E-13 | 1.32591E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 159.97 | mm | 0.64 | printed | lens table of Embodiment 3 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.14 |  | 0.005 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance, the distance to the screen, is calculated from the printed magnification. The
  phosphor is then at the inner face of the face plate, the last surface.
