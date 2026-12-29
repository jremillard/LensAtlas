# Projection lens, 5 elements, 23.053 mm, f/3.32

- lens: US5822128A/embodiment-2
- source: US5822128A
- example: Embodiment 2, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 23.053
- f_number: 3.32
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projection lenses for display elements and
projection systems comprising same". It has 5 elements and 4 aspheric surfaces. The focal length is
23.053 mm at f/3.32, with a half field of 38.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 847 from surface 1.
- Stop: 43.3159 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 92.3985 | 2 | 1.49084 / 57.07 | element 1, asphere |
| 2 | 24.9425 | 55.3159 | air | asphere |
| 3 | -27.3668 | 5 | 1.49084 / 57.07 | element 2, asphere |
| 4 | -24.8789 | 6 | air | asphere |
| 5 | 177.99 | 17 | 1.5168 / 64.1 | element 3 |
| 6 | -28.5371 | 10 | air |  |
| 7 | 71.147 | 1.5 | 1.846672 / 23.82 | element 4 |
| 8 | 24.5363 | 17 | 1.5168 / 64.1 | element 5 |
| 9 | -58.0667 | 29.7001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 2.9601E-06 | 2.4697E-09 | 4.3064E-13 |
| 2 | 0 | 1.6712E-06 | -8.3494E-09 | 3.4131E-11 |
| 3 | 0 | 9.251E-06 | -6.4616E-08 | -1.2929E-10 |
| 4 | 0 | 2.2946E-05 | 5.6326E-08 | 1.7998E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.05314 | mm | 0.0922 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints its distance behind the first lens as D.
