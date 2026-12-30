# Zoom lens, 5 elements, 4.5 mm, f/3.5

- lens: US7177096B2/embodiment-5
- source: US7177096B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.5
- f_number: 3.5
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PENTAX Corporation from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 4.5 mm at f/3.5, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 110.521 | 0.6 | 1.775 / 42.9 | element 1 |
| 2 | 3.448 | 1.12 | air |  |
| 3 | 8.666 | 0.85 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 33.933 | 6.26 | air | asphere |
| 5 | 3.417 | 1.29 | 1.80661 / 46.5 | element 3, asphere |
| 6 | 50 | 1.06 | 1.834 / 28.1 | element 4 |
| 7 | 2.739 | 1.4 | 1.66626 / 55.2 | element 5 |
| 8 | 20.949 | 4.6 | air | asphere |
| 9 | infinity | 0.9 | 1.51633 / 64.1 |  |
| 10 | infinity | 1.062232 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | -9.7801E-04 | -2.3469E-04 |
| 4 | 0 | -2.2414E-03 | -2.8013E-04 |
| 5 | 0 | -2.6377E-04 | 4E-05 |
| 8 | 0 | 9.7742E-03 | 2E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.5 | mm | 0.051 | printed | lens table of Embodiment 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 1.06 | mm | 0.006 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
