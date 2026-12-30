# Laser scanning lens, 3 elements, 134.89 mm

- lens: US5453870A/embodiment-1
- source: US5453870A
- example: Embodiment 1, in text.md
- type: laser scanning lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 134.89
- f_number: not given
- half_field_deg: 45.87
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning
system". It has 3 elements and one aspheric surface. The focal length is 134.89 mm, with a half
field of 45.87 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 37 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 45.87 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2822 | 15.6 | 1.48617 | element 1, asphere |
| 2 | -105 | 2 | air |  |
| 3 | -270 | 13.3 | 1.48617 | element 2 |
| 4 | -107 | 52 | air |  |
| 5 | -710 | 5 | 1.48617 | element 3 |
| 6 | -632.8 | 74.64 | air | to the image |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 |
|---|---|---|---|---|---|
| 1 | 4.12 | -1.64E-06 | -1.34E-07 | 2.77E-11 | -3.16E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 134.89 | mm | 0.54 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 208.59 | mm | 1.67 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
