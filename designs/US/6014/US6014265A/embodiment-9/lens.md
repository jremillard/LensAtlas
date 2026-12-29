# Zoom lens, 6 elements, 25.8 to 97 mm, f/4.6 to 9.5

- lens: US6014265A/embodiment-9
- source: US6014265A
- example: Embodiment 9, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 97
- f_number: 4.6 to 9.5
- half_field_deg: 33.25 to 10.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 25.8 to 97 mm at f/4.6 to 9.5, with a half field of
33.25 to 10.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 25.8 | 4.6 | 33.25 | 0.49468 | 1.39532 | 10.93606 | 4.9956 |
| 2 | 50 | 6.6 | 19.63 | 7.33918 | 6.13105 | 5.56265 | 20.29303 |
| 3 | 97 | 9.5 | 10.23 | 14.45283 | 10.6289 | 1.95054 | 46.91614 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.1166 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -77.9057 | 0.2762 | air |  |
| 3 | 102.594 | 2.6646 | 1.48749 / 70.23 | element 2 |
| 4 | -32.0143 | d4 | air |  |
| 5 | 13.278 | 1.9957 | 1.72825 / 28.46 | element 3 |
| 6 | 20.3381 | 4.4624 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -10.2463 | 1.2235 | 1.80518 / 25.42 | element 4 |
| 9 | -15.4261 | 1.2066 | air |  |
| 10 | 27.0204 | 4.2278 | 1.51633 / 64.14 | element 5 |
| 11 | -12.1006 | d11 | air | asphere |
| 12 | -10.264 | 1.5 | 1.6968 / 55.53 | element 6, asphere |
| 13 | 483.149 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.8159 | 6.2157E-07 | -1.7728E-10 | -8.1699E-11 |
| 12 | -2.3391 | -1.5789E-10 | -7.9115E-09 | 4.2279E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 9 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.25 deg, position 1 | 17.3 | mm | 0.346 | printed | lens table of Embodiment 9 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 9 in text.md |
| f_3 | focal length | position 3 | 97 | mm | 0.388 | printed | lens table of Embodiment 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 15.0102). The
  patent means something else, or the number was misread.
