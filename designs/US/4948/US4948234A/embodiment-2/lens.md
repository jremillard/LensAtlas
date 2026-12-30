# Zoom lens, 12 elements, 9 to 27 mm, f/2.8

- lens: US4948234A/embodiment-2
- source: US4948234A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9 to 27
- f_number: 2.8
- half_field_deg: 25 to 9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 12 elements and
1 aspheric surface. The focal length is 9 to 27 mm at f/2.8, with a half field of 25 to 9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d6 | d9 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 9 | 2.8 | 25 | 0.6 | 8.097 | 8.315 | 0.2663849 |
| 2 | 15.6 | 2.8 | not given | 7.074 | 3 | 6.938 | 0.2662423 |
| 3 | 27 | 2.8 | 9 | 12.212 | 3.5 | 1.3 | 0.2662612 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.672 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 15.3349 | 0.55 | air |  |
| 3 | 16.5 | 6 | 1.6968 / 55.52 | element 2 |
| 4 | infinity | d4 | air |  |
| 5 | 116.0978 | 0.9 | 1.6968 / 55.52 | element 3 |
| 6 | 9.2964 | d6 | air |  |
| 7 | -17.4712 | 0.9 | 1.6968 / 55.52 | element 4 |
| 8 | 13.6071 | 1.6 | 1.84666 / 23.78 | element 5 |
| 9 | infinity | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 9.4296 | 6.1151 | 1.7725 / 49.66 | element 6 |
| 12 | -14.5653 | 0.22 | air |  |
| 13 | -10.9767 | 0.9 | 1.84666 / 23.78 | element 7 |
| 14 | 11.6146 | 1 | air |  |
| 15 | 11.2918 | 3.2 | 1.7495 / 35.27 | element 8 |
| 16 | -16.3413 | 1 | air | asphere |
| 17 | infinity | 9.1 | 1.51633 / 64.15 | element 9 |
| 18 | infinity | 5.1 | 1.54771 / 62.83 | element 10 |
| 19 | infinity | 0.9 | air |  |
| 20 | infinity | 0.7 | 1.51633 / 64.15 | element 11 |
| 21 | infinity | 0.31 | air |  |
| 22 | infinity | 0.6 | 1.48749 / 70.2 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 16 | 0 | 2.4822E-04 | 1.3801E-05 | -4.0685E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9 | mm | 0.036 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 15.6 | mm | 0.0624 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 27 | mm | 0.108 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_1` (calculated 9.2712), `f_2`
  (calculated 15.258), `f_3` (calculated 26.189). The spaces of all three embodiments give the same
  difference (3 %), and the image stays in place within 0.001 mm. So the tables are right and the
  printed focal lengths are rounded.
- The text prints r7 = 17.4712 mm. It is -17.4712 mm: the lens group is concave to the front as in
  the other embodiments, and only so the image stays in place while zooming.
- The table was read by an AI from the text of the patent and traced before it was taken.
