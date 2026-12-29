# Projection lens, 7 elements, 170.05 mm, f/1.24

- lens: US5066113A/embodiment-6
- source: US5066113A
- example: Embodiment 6, in text.md
- type: projection lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 170.05
- f_number: 1.24
- half_field_deg: 24.6
- magnification: -0.0594
- wavelength_um: 0.5461
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projecting lens". It has 7 elements and 4
aspheric surfaces. The focal length is 170.05 mm at f/1.24, with a half field of 24.6 degrees. It is
used at a magnification of -0.0594.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 3115 from surface 1.
- Stop: 19.5 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.6 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.914 | 20 | 1.59142 / 61 | element 1 |
| 2 | 188.949 | 6 | air |  |
| 3 | 160.632 | 8.5 | 1.72311 / 29.3 | element 2 |
| 4 | 93.944 | 12.4 | air |  |
| 5 | 112 | 19.5 | 1.49354 / 57.2 | element 3, asphere |
| 6 | 137 | 46.5 | air | asphere |
| 7 | 124.915 | 38 | 1.59142 / 61 | element 4 |
| 8 | -110.052 | 7 | 1.76168 / 27.3 | element 5 |
| 9 | -182.929 | 21.5 | air |  |
| 10 | 630 | 19 | 1.49354 / 57.2 | element 6, asphere |
| 11 | 730 | 53.5 | air | asphere |
| 12 | -80.551 | 7 | 1.62409 / 36.1 | element 7 |
| 13 | infinity | 21 | 1.4349 / 56.3 |  |
| 14 | infinity | 7 | 1.53604 / 51.3 |  |
| 15 | infinity | -0.0006448313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -2.651E-07 | -3.532E-11 | -6.293E-15 | 9E-19 |
| 6 | 0 | -1.407E-07 | -3.285E-11 | -2.883E-15 | 1E-18 |
| 10 | -6 | 1.374E-07 | -1.864E-12 | -1.644E-15 | 7E-19 |
| 11 | 4 | 3.263E-07 | 2.697E-12 | 4.279E-15 | -4E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 170.05 | mm | 0.68 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints three settings, with the magnifications 15.15, 16.83 and 20.20. The lens is
  given at the second one, with the printed distance to the screen. The magnification and the last
  thickness are calculated from it.
