# Zoom lens, 6 elements, 36 to 68.125 mm, f/3.7 to 7

- lens: US5479295A/embodiment-3
- source: US5479295A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 68.125
- f_number: 3.7 to 7
- half_field_deg: 30.4 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Compact zoom lens". It has 6 elements and one
aspheric surface. The focal length is 36 to 68.125 mm at f/3.7 to 7, with a half field of 30.4 to
17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 |
|---|---|---|---|---|---|
| 1 | 36 | 3.7 | 30.4 | 13.3801 | 7.922871 |
| 2 | 50 | 5.1 | 23.2 | 7.1741 | 22.56168 |
| 3 | 68.125 | 7 | 17.5 | 2.9279 | 41.51659 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.8343 | 2.01 | 1.72 / 50.2 | element 1 |
| 2 | 35.7591 | 1.26 | air |  |
| 3 | -18.5943 | 2.51 | 1.79668 / 45.4 | element 2 |
| 4 | 15.9902 | 5.27 | 1.5186 / 70 | element 3 |
| 5 | -18.4406 | 0.13 | air |  |
| 6 | 53.3043 | 2.64 | 1.61272 / 58.5 | element 4 |
| 7 | -24.0702 | 2 | air |  |
| 8 | infinity | d8 | air | stop |
| 9 | -26.5375 | 2.51 | 1.73077 / 40.5 | element 5, asphere |
| 10 | -20.4058 | 5.4 | air |  |
| 11 | -11.9331 | 1.51 | 1.67025 / 57.5 | element 6 |
| 12 | -61.9007 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -3.675 | 1.653E-06 | 7.834E-08 | 1.939E-09 | -5.082E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 68.125 | mm | 0.273 | printed | lens table of Embodiment 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9239 | mm | 0.0317 | printed | lens table of Embodiment 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 22.5624 | mm | 0.0902 | printed | lens table of Embodiment 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.5168 | mm | 0.166 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Asphere: the patent does not say what its k means. As 1 + K it gives a spot in the tele position 3
  to 5 times smaller, so it is read that way.
- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 36.1776) and `f_2` (calculated 50.247) and `f_3` (calculated 68.4647). The
  patent means something else, or the number was misread.
