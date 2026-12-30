# Zoom lens, 18 elements, 4.46 to 60.6 mm, f/1.66

- lens: US6985303B2/embodiment-5
- source: US6985303B2
- example: Embodiment 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.46 to 60.6
- f_number: 1.66
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Rear focus zoom lens". It has 18 elements and
one aspheric surface. The focal length is 4.46 to 60.6 mm at f/1.66, with a half field of 36.2
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d19 | d35 |
|---|---|---|---|---|---|---|---|
| 1 | 4.46 | 1.66 | 36.2 | 0.81 | 56.18 | 2.31 | 8.259533 |
| 2 | 17.82 | 1.66 | not given | 22.79 | 27.39 | 9.13 | 8.264316 |
| 3 | 60.6 | 1.66 | not given | 31.86 | 8.52 | 18.92 | 8.29293 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 288.49 | 1.8 | 1.84665 / 23.8 | element 1 |
| 2 | 45.47 | 5.32 | air |  |
| 3 | 103.06 | 6.25 | 1.603 / 65.4 | element 2 |
| 4 | -103.06 | 0.1 | air |  |
| 5 | 40.39 | 6.95 | 1.7725 / 49.6 | element 3 |
| 6 | -564.06 | d6 | air |  |
| 7 | 65.87 | 0.8 | 1.8348 / 42.7 | element 4 |
| 8 | 15.47 | 2.7 | air |  |
| 9 | -84.01 | 0.8 | 1.8348 / 37.1 | element 5 |
| 10 | 51.25 | 2.03 | air |  |
| 11 | -21.05 | 0.8 | 1.8348 / 42.7 | element 6 |
| 12 | 11.67 | 4.98 | 1.80517 / 25.4 | element 7 |
| 13 | -63.2 | d13 | air |  |
| 14 | infinity | 2 | air | stop |
| 15 | -88.23 | 7.35 | 1.71299 / 53.8 | element 8 |
| 16 | -13.62 | 0.8 | 1.84665 / 23.8 | element 9 |
| 17 | -23.8 | 0.1 | air |  |
| 18 | 37.65 | 2.72 | 1.816 / 46.6 | element 10 |
| 19 | -387.6 | d19 | air |  |
| 20 | -32.34 | 0.8 | 1.804 / 46.6 | element 11 |
| 21 | 11.48 | 5.45 | 1.84665 / 23.8 | element 12 |
| 22 | 68.06 | 8.37 | air |  |
| 23 | -74.57 | 3.62 | 1.8348 / 42.7 | element 13 |
| 24 | 74.57 | 1 | air |  |
| 25 | 23.78 | 0.8 | 1.8348 / 42.7 | element 14 |
| 26 | 13.86 | 8.21 | 1.53171 / 48.8 | element 15 |
| 27 | -32.68 | 0.11 | air |  |
| 28 | 64.57 | 1 | 1.84665 / 23.8 | element 16 |
| 29 | 15.95 | 5.46 | 1.618 / 63.3 | element 17 |
| 30 | -60.55 | 0.1 | air |  |
| 31 | 158.8 | 3.33 | 1.497 / 81.5 | element 18, asphere |
| 32 | -29.86 | 0 | air |  |
| 33 | infinity | 21 | 1.70154 / 41.1 |  |
| 34 | infinity | 6.75 | 1.51633 / 64 |  |
| 35 | infinity | d35 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 31 | 0 | -9.5794E-06 | 1.178E-07 | -7.2785E-10 | 8.3737E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.46 | mm | 0.0178 | printed | lens table of Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | lens table of Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 60.6 | mm | 0.242 | printed | lens table of Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.25 | mm | 0.033 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_3` (calculated 8.29293). The
  patent means something else, or the number was misread.
