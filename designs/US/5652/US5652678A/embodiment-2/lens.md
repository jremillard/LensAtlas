# Zoom lens, 9 elements, 28.8 to 68 mm, f/3.6 to 4.67

- lens: US5652678A/embodiment-2
- source: US5652678A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.8 to 68
- f_number: 3.6 to 4.67
- half_field_deg: 38.27 to 17.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system with function for reducing
vibration". It has 9 elements and 2 aspheric surfaces. The focal length is 28.8 to 68 mm at f/3.6 to
4.67, with a half field of 38.27 to 17.51 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 |
|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.27 | 42.961 | 40.895525 |
| 2 | 68 | 4.67 | 17.51 | 3.235 | 71.335969 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 170.105 | 1.8 | 1.77279 | element 1 |
| 2 | 22.643 | 5.8 | air |  |
| 3 | 66.081 | 0.03 | 1.49712 | element 2, asphere |
| 4 | 66.081 | 1.97 | 1.50137 | element 3, asphere |
| 5 | 28.484 | 4.1 | air |  |
| 6 | 34.056 | 5.4 | 1.68893 | element 4 |
| 7 | 167.762 | d7 | air |  |
| 8 | 38.648 | 4 | 1.48749 | element 5 |
| 9 | -99.695 | 0.1 | air |  |
| 10 | 29.616 | 3.1 | 1.48749 | element 6 |
| 11 | 63.582 | 0.1 | air |  |
| 12 | 20.736 | 5.5 | 1.4645 | element 7 |
| 13 | -86.892 | 7.1 | 1.80384 | element 8 |
| 14 | 16.37 | 2.5 | air |  |
| 15 | 167.074 | 3 | 1.56732 | element 9 |
| 16 | -37.834 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.869E-06 | 4.974E-09 | 1.8843E-11 | 4.6657E-14 |
| 4 | 0 | 7.869E-06 | 4.974E-09 | 1.8843E-11 | 4.6657E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 41.107 | mm | 0.164 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 68 | mm | 0.272 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 57.546 | mm | 0.23 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text places the stop between the first and the second lens group, near the second, without a
  distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 40.8955),
  `bf_2` (calculated 71.336). The patent means something else, or the number was misread.
