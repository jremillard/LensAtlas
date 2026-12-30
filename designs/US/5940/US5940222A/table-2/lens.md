# Mirror telescope zoom for long-range cameras, 600 to 3200 mm

- lens: US5940222A/table-2
- source: US5940222A
- example: Table II
- type: telescope, mirrors and lenses
- elements: 17
- surfaces: sphere, conic, mirror
- materials: model glass
- configurations: 3
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

Two mirrors make a first image behind the secondary mirror, and a relay with two moving groups
enlarges it by a factor of 1.5 to 8. The field group consists of two cemented doublets. The plane
blocks at the end stand for an image rotator and the color-splitting prism of a camera with three
sensors.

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
- Image: surface 26, plane.

| position | focal length | F-number | d8 | d16 | d19 |
|---|---|---|---|---|---|
| 1 | 600 | 3 | 103.9696 | 6.9232 | 2.3896 |
| 2 | 1900 | 9.5 | 27.651 | 17.9878 | 67.6435 |
| 3 | 3200 | 16 | 4 | 105.2295 | 4.0529 |

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | conic | -421.5798282484 | -158.75 | mirror | primary mirror |
| 2 | conic | -219.3006502264 | 105.23 | mirror | secondary mirror |
| 3 | sphere | -8.5 | 3.5 | 1.71736 / 29.5 |  |
| 4 | sphere | -34.7768 | 6.5 | 1.67003 / 47.1 |  |
| 5 | sphere | -10.8449 | 6.6527 | air |  |
| 6 | sphere | -199.1567 | 10 | 1.43875 / 94.9 |  |
| 7 | sphere | -11.8026 | 3 | 1.55836 / 54.1 |  |
| 8 | sphere | -31.8803 | d8 | air |  |
| 9 | sphere | -150.6013 | 5.165 | 1.43875 / 94.9 |  |
| 10 | sphere | -72.8013 | 3 | 1.55836 / 54.1 |  |
| 11 | sphere | -104.8341 | 1 | air |  |
| 12 | sphere | 40.2247 | 9.67 | 1.43875 / 94.9 |  |
| 13 | sphere | -102.3383 | 1 | air |  |
| 14 | sphere | 128.1979 | 3 | 1.55836 / 54.1 |  |
| 15 | sphere | 22.7906 | 12 | 1.43875 / 94.9 |  |
| 16 | sphere | -95.6686 | d16 | air |  |
| 17 | sphere | -32.4758 | 4 | 1.43875 / 94.9 |  |
| 18 | sphere | -178.3732 | 5 | 1.55836 / 54.1 |  |
| 19 | sphere | -62.2693 | d19 | air |  |
| 20 | sphere | infinity | 12.5 | 1.5168 / 64.1 |  |
| 21 | sphere | infinity | 37.5 | 1.5168 / 64.1 |  |
| 22 | sphere | infinity | 8 | air |  |
| 23 | sphere | infinity | 30 | 1.60342 / 38.0 |  |
| 24 | sphere | infinity | 16.2 | 1.5168 / 64.1 |  |
| 25 | sphere | infinity | 5.7998 | air |  |
| 26 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 1 | -1 |
| 2 | -10.139924 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 600 | mm | 2.4 | printed | zoom table |
| f_2 | focal length | position 2 | 1900 | mm | 7.6 | printed | zoom table |
| f_3 | focal length | position 3 | 3200 | mm | 12.8 | printed | zoom table |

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
  1.71736).
- The table prints the curvatures of the aspheric surfaces; the radii here are calculated from them.
- The table was read by an AI from the text of the patent and traced before it was taken.
