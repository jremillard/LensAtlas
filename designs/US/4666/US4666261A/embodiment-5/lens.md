# Projection lens, 4 elements, 160 mm, f/1.25

- lens: US4666261A/embodiment-5
- source: US4666261A
- example: Embodiment 5 in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 160
- f_number: 1.25
- magnification: 0.14
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Konishiroku Photo Industry Co., Ltd. from the patent "Projection lens for a
television projector". It has 4 elements and 3 aspheric surfaces. The focal length is 160 mm at
f/1.25.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 1292.77 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 7 | 1.492 / 58.3 | element 1 |
| 2 | infinity | 155 | air | asphere |
| 3 | 203.18 | 28 | 1.492 / 58.3 | element 2 |
| 4 | -611.281 | 1 | air |  |
| 5 | 258.709 | 18 | 1.492 / 58.3 | element 3 |
| 6 | -418.782 | 153 | air | asphere |
| 7 | -81.913 | 4 | 1.492 / 58.3 | element 4, asphere |
| 8 | infinity | 7.69 | air |  |
| 9 | infinity | 10 | 1.51633 / 64.1 | plate |
| 10 | infinity | -0.0001050839 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 5.46269E-08 | 1.57482E-12 | 3.48511E-17 | 3.12891E-22 |
| 6 | -0.498055 | 3.43615E-08 | 7.36391E-14 | 4.02593E-19 | -2.85943E-22 |
| 7 | -1.18278 | -2.53718E-07 | 2.44998E-11 | 1.86146E-16 | 8.40878E-23 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 160 | mm | 0.64 | printed | Embodiment 5 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.14 |  | 0.005 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance, the distance to the screen, is calculated from the printed magnification. The
  picture tube then lies exactly at the inner face of its glass plate, the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
