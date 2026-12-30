# Video lens, 8 elements, 9.28 to 52.5 mm, f/1.87 to 1.43

- lens: US5155630A/embodiment-4
- source: US5155630A
- example: Table 4, Embodiment 4 in text.md
- type: video lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.28 to 52.5
- f_number: 1.87 to 1.43
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Minolta Camera Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 9.28 to 52.5 mm at f/1.87 to 1.43. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 52.5 | 1.87 | 33.539 | 3.3 | 9.3 | 7 | 7.269676 |
| 2 | 19 | 1.64 | 17.203 | 19.367 | 6.483 | 9.817 | 7.33719 |
| 3 | 9.28 | 1.43 | 2 | 34.839 | 7.883 | 8.417 | 7.293733 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.59 | 1.8 | 1.84666 / 23.83 | element 1 |
| 2 | 23.368 | 1.3 | air |  |
| 3 | 24.663 | 6 | 1.7725 / 49.77 | element 2 |
| 4 | 733.105 | d4 | air |  |
| 5 | -84.911 | 1.1 | 1.7725 / 49.77 | element 3 |
| 6 | 9.846 | 2.3 | air | asphere |
| 7 | 14.435 | 3.6 | 1.84666 / 23.83 | element 4 |
| 8 | 24.741 | d8 | air |  |
| 9 | infinity | 2.2 | air | stop |
| 10 | -5982.289 | 3 | 1.7725 / 49.77 | element 5, asphere |
| 11 | -32.723 | d11 | air |  |
| 12 | 53.511 | 1.7 | 1.84666 / 23.83 | element 6 |
| 13 | 15.402 | 5.5 | 1.713 / 53.93 | element 7 |
| 14 | -21.669 | d14 | air |  |
| 15 | infinity | 6 | 1.5168 / 64.2 | element 8 |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | 0 | -8.0315E-05 | 3.0674E-07 | -2.1362E-08 | 1.2817E-10 | -9.041E-13 |
| 10 | 0 | -4.7601E-05 | 7.1711E-07 | -2.79E-08 | 4.1035E-10 | -2.2528E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 52.5 | mm | 0.21 | printed | Table 4, Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 19 | mm | 0.076 | printed | Table 4, Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 9.28 | mm | 0.0371 | printed | Table 4, Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 19.133). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The patent prints epsilon; K = epsilon - 1 (epsilon 0.1 x 10 = 1 is a sphere with added terms).
- The flat surface 9 is taken as the stop; it moves with no lens.
- The image moves by 0.07 mm during the zoom, more than in the other embodiments: one of the numbers
  of the fourth lens group is probably misprinted.
- The table was read by an AI from the text of the patent and traced before it was taken.
