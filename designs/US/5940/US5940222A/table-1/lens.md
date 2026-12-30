# Mirror telescope zoom for long-range cameras, 600 to 3200 mm

- lens: US5940222A/table-1
- source: US5940222A
- example: Table I
- type: telescope, mirrors and lenses
- elements: 16
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Two mirrors make a first image behind the secondary mirror, and a relay with two moving groups
enlarges it by a factor of 1.5 to 8. The first relay lens has a conic surface. The plane blocks at
the end stand for an image rotator and the color-splitting prism of a camera with three sensors.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter 200.
- Field: image heights up to 5.5.
- Image: surface 25, plane.

| position | focal length | F-number | d7 | d15 | d18 |
|---|---|---|---|---|---|
| 1 | 600 | 3 | 90.9132 | 4 | 2 |
| 2 | 1900 | 9.5 | 25.414 | 14.9275 | 56.5726 |
| 3 | 3200 | 16 | 4 | 90.9132 | 2 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -422.197453305 | -159.7406 | mirror | primary mirror |
| 2 | conic | -177.5161584083 | 127.0005 | mirror | secondary mirror |
| 3 | conic | -6.106239282 | 5.7755 | 1.67003 / 47.1 |  |
| 4 | sphere | -9.0246 | 8.7577 | air |  |
| 5 | sphere | -140.7635 | 15 | 1.43875 / 94.9 |  |
| 6 | sphere | -11.2018 | 3 | 1.55836 / 54.1 |  |
| 7 | sphere | -27.099 | d7 | air |  |
| 8 | sphere | 260.033 | 5.165 | 1.43875 / 94.9 |  |
| 9 | sphere | -106.2585 | 2.5 | 1.55836 / 54.1 |  |
| 10 | sphere | -186.5325 | 1 | air |  |
| 11 | sphere | 43.9105 | 7.8116 | 1.43875 / 94.9 |  |
| 12 | sphere | -91.1651 | 1 | air |  |
| 13 | sphere | 82.3824 | 2.5 | 1.55836 / 54.1 |  |
| 14 | sphere | 20.605 | 9.7747 | 1.43875 / 94.9 |  |
| 15 | sphere | -122.9296 | d15 | air |  |
| 16 | sphere | -45.4795 | 2.5 | 1.43875 / 94.9 |  |
| 17 | sphere | 203.338 | 3.3017 | 1.55836 / 54.1 |  |
| 18 | sphere | -195.6349 | d18 | air |  |
| 19 | sphere | infinity | 12.5 | 1.5168 / 64.1 |  |
| 20 | sphere | infinity | 37.5 | 1.5168 / 64.1 |  |
| 21 | sphere | infinity | 0.1 | air |  |
| 22 | sphere | infinity | 30 | 1.60342 / 38.0 |  |
| 23 | sphere | infinity | 16.2 | 1.5168 / 64.1 |  |
| 24 | sphere | infinity | 5.7998 | air |  |
| 25 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1 |
| 2 | -5.974761 |
| 3 | -0.499454 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 600 | mm | 2.4 | printed | zoom table |
| f_2 | focal length | position 2 | 1900 | mm | 7.6 | printed | zoom table |
| f_3 | focal length | position 3 | 3200 | mm | 60 | printed | zoom table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text says that the aperture stop is the secondary mirror.
- Aperture: the text scales the lens to an entrance pupil of 200 mm; the F-numbers of the table
  follow from it.
- Field: the text gives an image diagonal of 11 mm.
- Index: the table prints three decimals (1.438, 1.558, 1.670, 1.516, 1.603, 1.717). That is too
  coarse for this lens, whose relay enlarges eight times: the image would lie 4 to 7 mm off at the
  long end. The text names the glasses FPL53 and KzFSN2, so their full indexes 1.43875 and 1.55836
  are used here, and for the others the usual glasses with these numbers (1.67003, 1.5168, 1.60342,
  1.71736). At 3200 mm the focal length then comes out 1.5 % too long and the image 2.6 mm too far
  back; a shift of the first image by 0.04 mm explains both, so its tolerance is wider here.
- The table prints the curvatures of the aspheric surfaces; the radii here are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
