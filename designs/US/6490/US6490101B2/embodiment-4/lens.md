# Lens with several focus positions, 11 elements, 36 to 36.94 mm, f/3.6 to 4

- lens: US6490101B2/embodiment-4
- source: US6490101B2
- example: Embodiment 4, in text.md
- type: lens with several focus positions
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 36 to 36.94
- f_number: 3.6 to 4
- half_field_deg: 44.8
- magnification: 0 to -0.2
- wavelength_um: 0.5876
- reading: program

## Description

A lens with several focus positions by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent
"Wide-angle lens system". It has 11 elements and 2 aspheric surfaces. The focal length is 36 to
36.94 mm at f/3.6 to 4, with a half field of 44.8 degrees. It is used at a magnification of 0 to
-0.2. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d12 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | 44.8 | infinity | 0 | 11.274 | 57.8002 |
| 2 | 36.11 | 3.65 | 44.8 | 1434.993 | -0.025 | 10.321 | 58.75329 |
| 3 | 36.94 | 4 | 44.8 | 177.0548 | -0.2 | 3.464 | 65.60998 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.064 | 2.2 | 1.7725 / 49.6 | element 1 |
| 2 | 23.194 | 10.016 | air |  |
| 3 | 59.563 | 2 | 1.72916 / 54.7 | element 2 |
| 4 | 24.124 | 0.4 | 1.527 / 43.7 | element 3 |
| 5 | 20.3 | 12.107 | air | asphere |
| 6 | 53.743 | 5.485 | 1.7552 / 27.5 | element 4 |
| 7 | -1193.312 | 2.137 | air |  |
| 8 | -192.777 | 11 | 1.51742 / 52.4 | element 5 |
| 9 | -24.211 | 2 | 1.804 / 46.6 | element 6 |
| 10 | -760.091 | 0.165 | air |  |
| 11 | -440.523 | 8.739 | 1.51823 / 59 | element 7 |
| 12 | -29.12 | d12 | air |  |
| 13 | 35.438 | 5.24 | 1.48749 / 70.2 | element 8 |
| 14 | -61.231 | 1.5 | 1.84666 / 23.8 | element 9 |
| 15 | -132.245 | 9.424 | air |  |
| 16 | infinity | 12.318 | air | stop in the patent, stop |
| 17 | 97.265 | 1.492 | 1.84666 / 23.8 | 16 in the patent, element 10 |
| 18 | 47.378 | 0.949 | air | 17 in the patent |
| 19 | 182.535 | 2.752 | 1.58636 / 60.9 | 18 in the patent, element 11 |
| 20 | -97.141 | d20 | air | 19 in the patent, asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 3.06E-06 | 2.868E-09 | -1.268E-11 | 4.817E-16 |
| 20 | 0 | 7.658E-06 | 9.964E-09 | 2.314E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 57.8 | mm | 0.231 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 36.11 | mm | 0.144 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 58.75 | mm | 0.235 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 36.94 | mm | 0.148 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.61 | mm | 0.262 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification 0, -0.025, -0.2 but no object distance. The object distance
  and the last thickness are calculated from it.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 57.8505),
  `bf_3` (calculated 58.2217). The patent prints spaces for this position that do not give them.
