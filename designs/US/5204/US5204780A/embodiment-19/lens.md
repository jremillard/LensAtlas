# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-19
- source: US5204780A
- example: Embodiment 19, in text.md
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

- Object at a distance of 360.466 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.56 | 7.7 | 1.805 / 41 | element 1 |
| 2 | 127.84 | 3.95 | air |  |
| 3 | -545.95 | 2.4 | 1.584 / 31 | element 2 |
| 4 | 30.72 | 13.27 | air | asphere |
| 5 | 216.19 | 5.01 | 1.4914 / 57.8 | element 3 |
| 6 | -90.58 | 329.952953 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | 0 | 3.1405E-09 | 1.3301E-12 | 3.0421E-14 | 8.5031E-13 | -5.7602E-15 | 0 |
| 6 | 0 | 8.7334E-07 | 6.0545E-09 | -5.3445E-11 | 9.3621E-16 | 2.9506E-17 | -7.3084E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 19 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Embodiment 19 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the lens is used at -1x and that its half angle of view is then 22.6 degrees.
  The object distance is not printed; it is calculated from that magnification.
