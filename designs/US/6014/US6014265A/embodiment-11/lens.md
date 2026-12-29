# Zoom lens, 6 elements, 23.2 to 87.3 mm, f/4.6 to 11.5

- lens: US6014265A/embodiment-11
- source: US6014265A
- example: Embodiment 11, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 23.2 to 87.3
- f_number: 4.6 to 11.5
- half_field_deg: 37.43 to 11.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom optical system". It has 6 elements
and 2 aspheric surfaces. The focal length is 23.2 to 87.3 mm at f/4.6 to 11.5, with a half field of
37.43 to 11.54 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 23.2 | 4.6 | 37.43 | 0.55421 | 2.13876 | 9.56067 | 4.49962 |
| 2 | 45 | 7.3 | 21.35 | 6.77774 | 7.28479 | 4.75116 | 17.76807 |
| 3 | 87.3 | 11.5 | 11.54 | 15.8336 | 12.01005 | 1.48506 | 39.59696 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.6265 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | -60.3264 | 0.2589 | air |  |
| 3 | 67.8623 | 3.28 | 1.48749 / 70.23 | element 2 |
| 4 | -37.1229 | d4 | air |  |
| 5 | 12.422 | 2.0932 | 1.72825 / 28.46 | element 3 |
| 6 | 16.6622 | 2.8917 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -9.193 | 1.4935 | 1.80518 / 25.43 | element 4 |
| 9 | -12.6836 | 0.2 | air |  |
| 10 | 22.9266 | 5.4107 | 1.48749 / 70.23 | element 5 |
| 11 | -10.868 | d11 | air | asphere |
| 12 | -9.8042 | 1.5 | 1.72916 / 54.68 | element 6, asphere |
| 13 | 1636.6644 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.768E-06 | -2.4167E-08 | -1.8315E-16 |
| 12 | -1.6076 | 1.1775E-06 | -2.4335E-08 | 8.7355E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 23.2 | mm | 0.0928 | printed | lens table of Embodiment 11 in text.md |
| ih_1 | image height of the chief ray, magnitude | 37.43 deg, position 1 | 17.3 | mm | 0.346 | printed | lens table of Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 45 | mm | 0.18 | printed | lens table of Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 87.3 | mm | 0.349 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 15.2303). The
  patent means something else, or the number was misread.
