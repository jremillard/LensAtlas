# Projection lens, 5 elements, 22.84 mm, f/4.17

- lens: US5822128A/embodiment-3
- source: US5822128A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 22.84
- f_number: 4.17
- half_field_deg: 38.45
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Nikon Corporation from the patent "Projection lenses for display elements and
projection systems comprising same". It has 5 elements and 4 aspheric surfaces. The focal length is
22.84 mm at f/4.17, with a half field of 38.45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 847 from surface 1.
- Stop: 39.0572 behind surface 2, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 673.8857 | 2 | 1.49084 / 57.07 | element 1, asphere |
| 2 | 16.8044 | 62.5572 | air | asphere |
| 3 | -35.5898 | 5 | 1.49084 / 57.07 | element 2, asphere |
| 4 | -32.3543 | 6 | air | asphere |
| 5 | 87.1267 | 17 | 1.464501 / 65.77 | element 3 |
| 6 | -39.4225 | 10 | air |  |
| 7 | 101.8354 | 1.5 | 1.805189 / 25.35 | element 4 |
| 8 | 30.1115 | 17 | 1.464501 / 65.77 | element 5 |
| 9 | -58.7438 | 58.4128 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 9.0226E-06 | -4.8807E-10 | 5.2307E-12 |
| 2 | 0 | -1.278E-05 | 7.3132E-09 | -4.0791E-11 |
| 3 | 0 | 2.5293E-06 | -6.0141E-09 | -1.0841E-10 |
| 4 | 0 | 8.1843E-06 | -4.1832E-10 | 7.577E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 22.84027 | mm | 0.0914 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Stop: the patent prints its distance behind the first lens as D.
