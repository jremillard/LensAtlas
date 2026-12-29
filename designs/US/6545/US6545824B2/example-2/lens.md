# Lens with several focus positions, 11 elements, 35.35 to 32.43 mm, f/3.6

- lens: US6545824B2/example-2
- source: US6545824B2
- example: Example 2, in text.md
- type: lens with several focus positions
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 35.35 to 32.43
- f_number: 3.6
- half_field_deg: 44.88
- magnification: 0 to -0.1
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Pentax Corporation from the patent "Wide-angle lens system".
It has 11 elements and 2 aspheric surfaces. The focal length is 35.35 to 32.43 mm at f/3.6, with a
half field of 44.88 degrees. It is used at a magnification of 0 to -0.1. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d7 | d12 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 35.35 | 3.6 | 44.88 | infinity | 0 | 9.164 | 10.964 | 57.99746 |
| 2 | 32.43 | 3.6 | not given | 313.1243 | -0.1 | 11.073 | 9.056 | 57.99663 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.717 | 2.4 | 1.72916 / 54.7 | element 1 |
| 2 | 24.747 | 8.97 | air |  |
| 3 | 59.955 | 2.4 | 1.72916 / 54.7 | element 2 |
| 4 | 24.755 | 0.2 | 1.53256 / 45.9 | element 3 |
| 5 | 20.868 | 8.459 | air | asphere |
| 6 | 166.499 | 2 | 1.7725 / 49.6 | element 4 |
| 7 | 109.654 | d7 | air |  |
| 8 | 91.029 | 8 | 1.80518 / 25.4 | element 5 |
| 9 | 2319.019 | 2.569 | air |  |
| 10 | 35.31 | 11 | 1.53996 / 59.5 | element 6 |
| 11 | -29.513 | 2 | 1.801 / 35 | element 7 |
| 12 | -44.821 | d12 | air |  |
| 13 | 110.52 | 3.435 | 1.497 / 81.6 | element 8 |
| 14 | -57.66 | 0.58 | air |  |
| 15 | -32.433 | 1.5 | 1.8061 / 33.3 | element 9 |
| 16 | -194.75 | 2 | air |  |
| 17 | infinity | 7.241 | air | stop in the patent, stop |
| 18 | 78.614 | 3 | 1.80518 / 25.4 | 17 in the patent, element 10 |
| 19 | 39.776 | 1.064 | air | 18 in the patent |
| 20 | 102.375 | 3.87 | 1.58636 / 60.9 | 19 in the patent, element 11 |
| 21 | -39.58 | d21 | air | 20 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 2.898E-06 | -6.016E-10 | -1.043E-11 |
| 21 | 0 | 4.805E-06 | 7.12E-09 | -1.293E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.35 | mm | 0.141 | printed | lens table of Example 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 58 | mm | 0.232 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 32.43 | mm | 0.13 | printed | lens table of Example 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58 | mm | 0.232 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification 0 and -0.1 but no object distance. The object distance and the
  last thickness are calculated from it.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 54.7535). The
  patent prints spaces for this position that do not give them.
