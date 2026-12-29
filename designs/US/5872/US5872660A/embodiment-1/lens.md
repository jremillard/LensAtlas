# Zoom lens, 8 elements, 6.2 to 16.1 mm, f/4.1 to 5.8

- lens: US5872660A/embodiment-1
- source: US5872660A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 16.1
- f_number: 4.1 to 5.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Taking lens system". It has 8 elements and one
aspheric surface. The focal length is 6.2 to 16.1 mm at f/4.1 to 5.8. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 7 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d7 | d15 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 4.1 | not given | 4.458 | 3.7 | 3 | 0.435384 |
| 2 | 10.1 | 5 | not given | 0.852 | 3 | 6.252 | 0.393727 |
| 3 | 16.1 | 5.8 | not given | 0.801 | 0.5 | 11.302 | 0.286723 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.715 | 0.53 | 1.77551 / 37.9 | element 1 |
| 2 | 4.889 | 1 | air |  |
| 3 | 8.623 | 0.35 | 1.713 / 53.93 | element 2 |
| 4 | 3.826 | 0.9 | air |  |
| 5 | 5.546 | 1.2 | 1.67339 / 29.25 | element 3 |
| 6 | 12.446 | d6 | air | asphere |
| 7 | infinity | d7 | air | stop |
| 8 | 5.871 | 1.35 | 1.58913 / 61.11 | element 4 |
| 9 | -11.302 | 0.1 | air |  |
| 10 | 3.918 | 1.25 | 1.5168 / 64.2 | element 5 |
| 11 | 37.865 | 0.4 | air |  |
| 12 | -9.897 | 0.8 | 1.80741 / 31.59 | element 6 |
| 13 | 3.5 | 0.6 | air |  |
| 14 | 58.47 | 0.9 | 1.59551 / 39.22 | element 7 |
| 15 | -7.371 | d15 | air |  |
| 16 | infinity | 4 | 1.5168 / 64.2 |  |
| 17 | infinity | 1 | air |  |
| 18 | 11.745 | 1.1 | 1.5168 / 64.2 | element 8 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -1.0802E-03 | 1.5043E-05 | -1.3724E-05 | 1.2976E-06 | -5.7816E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 16.1 | mm | 0.0644 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 16.2496). The
  patent means something else, or the number was misread.
