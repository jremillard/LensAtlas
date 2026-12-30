# Zoom lens, 9 elements, 25.87 to 48.7 mm, f/3.9 to 7.3

- lens: US5280390A/example-4
- source: US5280390A
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 25.87 to 48.7
- f_number: 3.9 to 7.3
- half_field_deg: 39.3 to 24.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo K.K. from the patent "Zoom lens system". It has 9 elements and 2
aspheric surfaces. The focal length is 25.87 to 48.7 mm at f/3.9 to 7.3, with a half field of 39.3
to 24.3 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.046 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d11 | d17 |
|---|---|---|---|---|---|
| 1 | 25.87 | 3.9 | 39.3 | 8.786 | 8.837742 |
| 2 | 48.7 | 7.3 | 24.3 | 1.97 | 37.085507 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 161.33 | 1.4 | 1.834 / 37.2 | element 1 |
| 2 | 11.508 | 3.62 | air |  |
| 3 | -104.61 | 1.947 | 1.49176 / 57.4 | element 2, asphere |
| 4 | -100.813 | 0.15 | air |  |
| 5 | 14.399 | 3.16 | 1.71736 / 29.5 | element 3 |
| 6 | 98.949 | 5.048 | air |  |
| 7 | 20.087 | 3.771 | 1.48749 / 70.2 | element 4 |
| 8 | -9.398 | 1.37 | 1.84666 / 23.8 | element 5 |
| 9 | -15.717 | 2.092 | air |  |
| 10 | -25.783 | 1.4 | 1.49176 / 57.4 | element 6 |
| 11 | -17.398 | d11 | air | asphere |
| 12 | -19.188 | 2.536 | 1.80518 / 25.4 | element 7 |
| 13 | -13.125 | 2.85 | air |  |
| 14 | -11.99 | 1.35 | 1.834 / 37.2 | element 8 |
| 15 | -18.46 | 1.784 | air |  |
| 16 | -12.579 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -41.56 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -3.2349485E-05 | 7.1985252E-08 | -3.1742409E-09 |
| 11 | 0 | 8.5463783E-05 | 1.2715046E-06 | -1.7976101E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.87 | mm | 0.103 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.74 | mm | 0.035 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 48.7 | mm | 0.195 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 37.08 | mm | 0.148 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the text says that it is between the cemented lens and the positive lens of the second half
  of the first group.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1` (calculated 8.83774). The
  patent means something else, or the number was misread.
