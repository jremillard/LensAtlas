# Projection lens, 3 elements, 160 mm, f/1.25

- lens: US4666261A/embodiment-2
- source: US4666261A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 3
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
television projector". It has 3 elements and 3 aspheric surfaces. The focal length is 160 mm at
f/1.25, at a magnification of -0.14.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1306.061502 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.492 / 58.3 |  |
| 2 | infinity | 155 | air | asphere |
| 3 | 192.441 | 28 | 1.51633 / 64.1 | element 1 |
| 4 | -595.394 | 1 | air |  |
| 5 | 279.615 | 15 | 1.492 / 58.3 | element 2 |
| 6 | -501.799 | 153 | air | asphere |
| 7 | -76.225 | 4 | 1.492 / 58.3 | element 3, asphere |
| 8 | infinity | 8.19 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 |  |
| 10 | infinity | -0.004412 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.61639E-08 | 9.98697E-13 | 2.68664E-17 | 2.74747E-22 |
| 6 | -0.877846 | 3.16279E-08 | 8.6381E-13 | -4.84206E-17 | 1.37543E-21 |
| 7 | -1.31926 | -5.74981E-07 | 3.91073E-10 | -1.26027E-13 | 1.3259E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 160 | mm | 0.64 | printed | lens table of Embodiment 2 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.14 |  | 0.005 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance, the distance to the screen, is calculated from the printed magnification. The
  phosphor is then at the inner face of the face plate, the last surface.
