# Zoom lens, 6 elements, 3.6 to 12 mm, f/2

- lens: US5570234A/embodiment-1
- source: US5570234A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.6 to 12
- f_number: 2
- half_field_deg: 32 to 10.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact wide-angle variable focal length
lens system". It has 6 elements and 3 aspheric surfaces. The focal length is 3.6 to 12 mm at f/2,
with a half field of 32 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d7 | d13 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.6 | 2 | 32 | 0.8 | 10.5558 | 6.2418 | 1.6065 | 0.9981051 |
| 2 | 6.6 | 2 | not given | 7.2807 | 4.0751 | 4.5142 | 3.3341 | 0.9980932 |
| 3 | 12 | 2 | 10.5 | 10.3558 | 1 | 1 | 6.8483 | 0.9980939 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.8752 | 2 | 1.48749 / 70.2 | element 1 |
| 2 | 123.5203 | d2 | air |  |
| 3 | 59.3562 | 0.8 | 1.7725 / 49.66 | element 2 |
| 4 | 3.857 | 2.395 | air |  |
| 5 | -24.9968 | 2.13 | 1.80518 / 25.43 | element 3 |
| 6 | -13.7018 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 5.6016 | 3.915 | 1.6691 / 55.4 | element 4, asphere |
| 9 | -9.9579 | 0.5 | air |  |
| 10 | -8.6062 | 0.75 | 1.80518 / 25.43 | element 5 |
| 11 | 16.2769 | 1.647 | air |  |
| 12 | 24.7101 | 1.2 | 1.6691 / 55.4 | element 6, asphere |
| 13 | -14.1635 | d13 | air |  |
| 14 | infinity | 2.9 | 1.51633 / 64.15 |  |
| 15 | infinity | 1.6 | 1.54771 / 62.83 |  |
| 16 | infinity | 1 | air |  |
| 17 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 6 | 0 | -7.4939E-04 | 7.8345E-06 | -2.8126E-06 |
| 8 | 0 | -4.5665E-04 | 3.5705E-06 | -1.036E-06 |
| 12 | 0 | -1.0513E-03 | -1.1837E-04 | 5.9421E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 6.6 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 12 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 6.47598). The
  printed focal length seems to be rounded, or a printed space is slightly off.
- Aperture: the patent prints f/2 once for all positions. At position 3 the outer rays of f/2 do not
  get through the table, so the lens is slower there.
