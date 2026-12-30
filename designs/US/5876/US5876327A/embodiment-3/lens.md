# Camera lens for endoscopes, 5 elements, 18.9 mm

- lens: US5876327A/embodiment-3
- source: US5876327A
- example: Embodiment 3 in text.md
- type: camera lens for endoscopes
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.9
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Imaging apparatus for
endoscopes". It has 5 elements and 1 aspheric surface. The focal length is 18.9 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.7725 / 49.6 |  |
| 2 | infinity | 9.8 | 1.7725 / 49.6 |  |
| 3 | infinity | 1 | 1.56384 / 60.7 | element 1 |
| 4 | 989 | 1 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 11.1474 | 3 | 1.72916 / 54.68 | element 2 |
| 7 | infinity | 2 | air |  |
| 8 | -28.1387 | 2 | 1.7552 / 27.51 | element 3 |
| 9 | 5.0528 | 1.7 | air |  |
| 10 | 42.0446 | 3 | 1.762 / 40.1 | element 4 |
| 11 | -34.699 | 2.0653 | air |  |
| 12 | -86.4013 | 3.0118 | 1.72916 / 54.68 | element 5 |
| 13 | -8.3636 | 19.526 | air |  |
| 14 | infinity | -0.4783518 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.3568E-04 | -7.4319E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.9 | mm | 0.0756 | printed | Embodiment 3 in text.md |
| f_front | focal length of the fixed group | surfaces 6 to 11 | -38.308 | mm | 0.115 | printed | numerical data of embodiment 3 in text.md |
| f_focus | focal length of the focusing group | surfaces 12 to 13 | 12.496 | mm | 0.037 | printed | numerical data of embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere on the glass cover is there to cancel the spherical aberration of the endoscope in
  front. So this lens alone is not sharp at a large opening; at small ones it is.
- The lens stands behind the eyepiece of an endoscope and forms its picture on the image sensor of a
  video camera.
- Surfaces 1 to 4 are the sealed glass cover, surface 5 is the variable stop, surfaces 6 to 11 are
  the fixed imaging lens group and surfaces 12 to 13 are the focusing group.
- The table was read by an AI from the text of the patent and traced before it was taken.
