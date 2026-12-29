# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-20
- source: US5204780A
- example: Embodiment 20, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 180
- f_number: 10
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program
- magnification: -1

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for a copying
machine". It has 3 elements and 2 aspheric surfaces. The focal length is 180 mm at f/10, with a half
field of 22.6 degrees, at a magnification of -1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 362.956 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.05 | 7.7 | 1.7856 / 42.8 | element 1 |
| 2 | 119.23 | 3.97 | air |  |
| 3 | -878.47 | 2.4 | 1.584 / 31 | element 2 |
| 4 | 30.32 | 13.19 | air | asphere |
| 5 | 143.29 | 5.39 | 1.4914 / 57.8 | element 3 |
| 6 | -123.71 | 327.431186 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 2.0928E-09 | 1.3288E-12 | 1.6613E-14 | 1.1863E-14 | -4.6941E-16 | 0 |
| 6 | 0 | 8.8431E-07 | 1.4548E-08 | -8.4638E-11 | 3.6374E-16 | 1.1274E-17 | 3.4066E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 20 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the lens is used at -1x and that its half angle of view is then 22.6 degrees.
  The object distance is not printed; it is calculated from that magnification.
