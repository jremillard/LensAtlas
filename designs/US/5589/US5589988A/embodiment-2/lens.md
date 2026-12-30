# Camera lens, 8 elements, 35.7 mm, f/1.4

- lens: US5589988A/embodiment-2
- source: US5589988A
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.7
- f_number: 1.4
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon Corporation from the patent "Retrofocus-type wide angle lens system having a
fixed front lens group and a movable rear lens group". It has 8 elements and one aspheric surface.
The focal length is 35.7 mm at f/1.4, with a half field of 31.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 9 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 121.55 | 2 | 1.7481 / 52.06 | element 1 |
| 2 | 32.394 | 10.3 | air |  |
| 3 | -112.132 | 16 | 1.51454 / 54.56 | element 2 |
| 4 | 40.278 | 8 | 1.84042 / 43.34 | element 3 |
| 5 | -111.346 | 7.2 | air |  |
| 6 | 39.83 | 9 | 1.84042 / 43.34 | element 4 |
| 7 | -100.255 | 3.29 | 1.7552 / 27.64 | element 5 |
| 8 | 72.445 | 4.95 | air |  |
| 9 | infinity | 8.3 | air | stop |
| 10 | -30.564 | 1.4 | 1.86074 / 23 | element 6 |
| 11 | 138.064 | 1.3 | air |  |
| 12 | 330.741 | 10.6 | 1.80411 / 46.43 | element 7, asphere |
| 13 | -39.363 | 0.35 | air |  |
| 14 | -454.597 | 4.8 | 1.80411 / 46.43 | element 8 |
| 15 | -41.961 | 38 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.40565 | -1.088217E-05 | 1.722685E-08 | -6.285167E-11 | 1.329922E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.7 | mm | 0.143 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The space after surface 5, 8 of the patent is variable. The lens is given at one setting only, the
  first that the patent prints.
