# Zoom lens, 5 elements, 38.6 to 73.1 mm, f/4.8 to 9

- lens: US5796527A/embodiment-2
- source: US5796527A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.6 to 73.1
- f_number: 4.8 to 9
- half_field_deg: 27.95 to 16.45
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Small zoom optical system". It has 5 elements and
one aspheric surface. The focal length is 38.6 to 73.1 mm at f/4.8 to 9, with a half field of 27.95
to 16.45 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d11 |
|---|---|---|---|---|---|
| 1 | 38.6 | 4.8 | 27.95 | 13.2383 | 10.587403 |
| 2 | 56.3 | 6.9 | 20.8 | 6.8214 | 28.695078 |
| 3 | 73.1 | 9 | 16.45 | 3.5762 | 46.028381 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -39.35 | 1.5 | 1.7552 / 27.6 | element 1 |
| 2 | -101.3413 | 0.15 | air |  |
| 3 | 26.4436 | 3 | 1.58518 / 30.2 | element 2, asphere |
| 4 | 21.3298 | 4.5 | air |  |
| 5 | 37.7573 | 4.5 | 1.5168 / 64.1 | element 3 |
| 6 | -14.7141 | 0.5 | air |  |
| 7 | infinity | d7 | air | stop |
| 8 | -23.9406 | 3 | 1.58518 / 30.2 | element 4 |
| 9 | -16.8925 | 6 | air |  |
| 10 | -13.6127 | 1.8 | 1.79631 / 40.9 | element 5 |
| 11 | -79.7495 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.2867E-05 | -4.6629E-07 | -5.8074E-09 | 2.3495E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.6 | mm | 0.154 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 10.5872 | mm | 0.0423 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 56.3 | mm | 0.225 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.6943 | mm | 0.115 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 73.1 | mm | 0.292 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 46.0268 | mm | 0.184 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 1 as the conical coefficient. In its formula that is a sphere, K = 0 here.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
