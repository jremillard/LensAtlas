# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-15
- source: US5204780A
- example: Embodiment 15, in text.md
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

- Object at a distance of 363.55 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 34.64 | 7.7 | 1.7995 / 42.3 | element 1 |
| 2 | 137.06 | 1.5 | air |  |
| 3 | 1639.4 | 3.7 | 1.584 / 31 | element 2, asphere |
| 4 | 28.56 | 17.74 | air | asphere |
| 5 | 159.98 | 5.3 | 1.4914 / 57.8 | element 3 |
| 6 | -202.29 | 323.882617 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | 0 | -1.5797E-07 | 2.0725E-09 | -3.5825E-11 | 1.5895E-13 | 2.4109E-16 | -1.3211E-18 |
| 4 | 0 | 1.454E-09 | 2.2058E-11 | 7.0808E-16 | -1.4977E-17 | -3.1317E-19 | 7.7389E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 15 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.5 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the lens is used at -1x and that its half angle of view is then 22.6 degrees.
  The object distance is not printed; it is calculated from that magnification.
