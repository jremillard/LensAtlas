# Eyepiece, 3 elements, 1 mm, f/4

- lens: US5162945A/example-1
- source: US5162945A
- example: Example 1 in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 4
- half_field_deg: 28
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo K.K. from the patent "Ocular lens system". It has 3 elements and
one aspheric surface. The focal length is 1 mm at f/4, with a half field of 28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.901 | 0.34 | 1.51633 / 64.1 | element 1 |
| 2 | -1.162 | 0.017 | air |  |
| 3 | 1.675 | 0.531 | 1.492 / 57.4 | element 2, asphere |
| 4 | -0.632 | 0.169 | 1.585 / 29.9 | element 3 |
| 5 | -2.301 | 0.4918 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 5.138 | -2.17588E-01 | -3.22044E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US05162945-1.zmx` from the page [eyepieces](https://www.lens-designs.com/eyepieces) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
- The formula for the aspheric surfaces is a picture, so the text does not show it. The conic
  constant is read the usual way, 0 for a sphere.
- Stop: the drawing shows the eye in front of surface 1, but the patent does not print its
  distance.
