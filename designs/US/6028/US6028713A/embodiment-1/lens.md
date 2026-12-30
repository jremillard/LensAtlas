# Camera lens, 3 elements, 54.95 mm

- lens: US6028713A/embodiment-1
- source: US6028713A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 54.95
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Compact lens". It has 3 elements and
2 aspheric surfaces. The focal length is 54.95 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints the conic constant as one more than the usual one. K here is the usual one.

## System

- Object at infinity.
- Stop: 0.94 behind surface 4, as printed in the patent.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -23.8938 | 1.1752 | 1.58364 / 30.4 | element 1 |
| 2 | 114.6632 | 3.1472 | air | asphere |
| 3 | 12.5302 | 2.6633 | 1.49023 / 57.6 | element 2 |
| 4 | -23.2347 | 14.442 | air | asphere |
| 5 | -7.4988 | 1.598 | 1.49023 / 57.6 | element 3 |
| 6 | -15.3656 | 30.47 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0.00934 | 6.1888E-05 | -1.2583E-09 | -8.0788E-15 | -5.112E-20 |
| 4 | -0.72848 | 3.9535E-05 | 9.7559E-09 | 6.6614E-14 | 3.5636E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 54.95 | mm | 0.22 | printed | Embodiment 1 in text.md |
| bf | paraxial focus from the last surface |  | 30.47 | mm | 0.3297 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of the aspheric terms prints the curvature of surface 4 as -0.133355. This is the
  curvature of surface 5. The radius of -23.2347 is right: with it the printed focal length, back
  focus and length follow, and the picture is sharp.
- The table was read by an AI from the text of the patent and traced before it was taken.
