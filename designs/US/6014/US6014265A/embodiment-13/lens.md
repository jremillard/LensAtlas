# Zoom lens, 6 elements, 25.8 to 121.2 mm, f/4.6 to 10.5

- lens: US6014265A/embodiment-13
- source: US6014265A
- example: Embodiment 13, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.8 to 121.2
- f_number: 4.6 to 10.5
- half_field_deg: 33.19 to 8.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 25.8 to 121.2 mm at f/4.6 to 10.5, with a half field of
33.19 to 8.32 degrees. The table gives 3 positions.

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
| 1 | 25.8 | 4.6 | 33.19 | 0.49485 | 1.46761 | 11.26661 | 4.83931 |
| 2 | 55.9 | 6.7 | 17.62 | 8.81731 | 7.40303 | 5.43138 | 23.1935 |
| 3 | 121.2 | 10.5 | 8.32 | 17.2462 | 12.00263 | 1.90381 | 59.95041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -27.6313 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -70.3169 | 0.2942 | air |  |
| 3 | 150.1397 | 2.275 | 1.48749 / 70.23 | element 2 |
| 4 | -34.1618 | d4 | air |  |
| 5 | 13.6177 | 1.9779 | 1.72151 / 29.24 | element 3 |
| 6 | 20.9041 | 5.0142 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -9.9762 | 1.2942 | 1.80518 / 25.42 | element 4 |
| 9 | -15.6923 | 0.8147 | air |  |
| 10 | 25.5479 | 4.2347 | 1.51823 / 58.96 | element 5 |
| 11 | -11.364 | d11 | air | asphere |
| 12 | -9.8169 | 1.5 | 1.6968 / 55.53 | element 6, asphere |
| 13 | 1168.0658 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -0.8527 | -7.8672E-08 | 1.1264E-08 | -8.38E-11 |
| 12 | -2.3386 | -2.1307E-07 | -8.2513E-09 | 7.0584E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.8 | mm | 0.103 | printed | lens table of Embodiment 13 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.19 deg, position 1 | 17.3 | mm | 0.346 | printed | lens table of Embodiment 13 in text.md |
| f_2 | focal length | position 2 | 55.9 | mm | 0.224 | printed | lens table of Embodiment 13 in text.md |
| f_3 | focal length | position 3 | 121.2 | mm | 0.485 | printed | lens table of Embodiment 13 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 14.8229). The
  patent means something else, or the number was misread.
