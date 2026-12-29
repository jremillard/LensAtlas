# Projection lens, 4 elements, 22.92 mm

- lens: US5822128A/embodiment-4
- source: US5822128A
- example: Embodiment 4, in text.md
- type: projection lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 22.92
- f_number: not given
- half_field_deg: 38.35
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projection lenses for display elements and
projection systems comprising same". It has 4 elements and 4 aspheric surfaces. The focal length is
22.92 mm, with a half field of 38.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 38.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 177.2329 | 2 | 1.49084 / 57.07 | element 1, asphere |
| 2 | 19.4837 | 80.0716 | air | asphere |
| 3 | 43.5208 | 17 | 1.49084 / 57.07 | element 2, asphere |
| 4 | -37.7998 | 10 | air | asphere |
| 5 | 116.2438 | 1.5 | 1.805189 / 25.35 | element 3 |
| 6 | 23.9601 | 17 | 1.58913 / 61.09 | element 4 |
| 7 | -261.1596 | 40.534627 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 1.5007E-06 | 5.5734E-09 | 1.063E-12 |
| 2 | 0 | -6.9564E-06 | -3.0522E-08 | 5.3668E-11 |
| 3 | 0 | -4.5268E-06 | 2.9586E-09 | -1.1358E-12 |
| 4 | 0 | 3.5393E-06 | 1.5225E-09 | 1.3111E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.92002 | mm | 0.0917 | printed | lens table of Embodiment 4 in text.md |
| f_element1 | focal length of element 1 in air |  | -44.78418 | mm | 0.358 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | 44.77351 | mm | 0.358 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 29.7 | mm | 0.119 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  44.2604), `bf` (calculated 40.5346). The patent means something else, or the number was misread.
