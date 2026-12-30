# Eyepiece, 3 elements, 1 mm, f/2.2

- lens: US5305147A/embodiment-3
- source: US5305147A
- example: Embodiment 3, in text.md
- type: eyepiece
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Eyepiece lens system for endoscopes". It
has 3 elements and 2 aspheric surfaces. The focal length is 1 mm at f/2.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 58.4288 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 0.086.
- Image plane: the last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1171 | 1.51633 / 64.15 |  |
| 2 | infinity | 0.0351 | air |  |
| 3 | infinity | 0.1171 | air | stop |
| 4 | 0.4435 | 0.2026 | 1.6968 / 56.49 | element 1, asphere |
| 5 | -1.6836 | 0.0229 | air |  |
| 6 | -0.8947 | 0.2566 | 1.5927 / 35.29 | element 2 |
| 7 | 0.2588 | 0.3196 | air |  |
| 8 | 0.3883 | 0.3512 | 1.7725 / 49.66 | element 3, asphere |
| 9 | 1.5162 | 0.1756 | air |  |
| 10 | infinity | 0.1171 | 1.51633 / 64.15 |  |
| 11 | infinity | 0.0334861 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 4 | 0 | -1.0359E-01 | 2.5947E+00 | 0 |
| 8 | 0 | -8.2089E-01 | 5.5043E+00 | -1.6472E+02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the fiber bundle; the printed object distance is on the eye side.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
