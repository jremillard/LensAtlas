# Camera lens for endoscopes, 4 elements, 18.996 mm

- lens: US5876327A/embodiment-4
- source: US5876327A
- example: Embodiment 4 in text.md
- type: camera lens for endoscopes
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.996
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Imaging apparatus for
endoscopes". It has 4 elements and 1 aspheric surface. The focal length is 18.996 mm.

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
| 1 | infinity | 1.05 | 1.51633 / 64.15 |  |
| 2 | infinity | 9.8 | 1.7725 / 49.6 |  |
| 3 | infinity | 1 | 1.56384 / 60.7 | element 1 |
| 4 | 989 | 0.95 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 6.3668 | 3 | 1.72916 / 54.68 | element 2 |
| 7 | -180.7528 | 2 | air |  |
| 8 | -7.8316 | 2 | 1.7552 / 27.51 | element 3 |
| 9 | 5.1019 | 4.5 | air |  |
| 10 | 9.9451 | 3 | 1.762 / 40.1 | element 4 |
| 11 | -17.2809 | 2.33 | air |  |
| 12 | infinity | 3.08 | 1.54814 / 45.78 |  |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1.6 | 1.514 / 74 |  |
| 15 | infinity | 3 | air |  |
| 16 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 17 | infinity | 0.96 | air |  |
| 18 | infinity | -0.4802835 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.3568E-04 | -7.4319E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.996 | mm | 0.076 | printed | Embodiment 4 in text.md |
| f_front | focal length of the fixed group | surfaces 6 to 9 | -101.096 | mm | 0.303 | printed | numerical data of embodiment 4 in text.md |
| f_focus | focal length of the focusing group | surfaces 10 to 11 | 8.698 | mm | 0.026 | printed | numerical data of embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere on the glass cover is there to cancel the spherical aberration of the endoscope in
  front. So this lens alone is not sharp at a large opening; at small ones it is.
- The lens stands behind the eyepiece of an endoscope and forms its picture on the image sensor of a
  video camera.
- Surfaces 1 to 4 are the sealed glass cover, surface 5 is the variable stop, surfaces 6 to 9 are
  the fixed imaging lens group and surfaces 10 to 11 are the focusing group.
- The table was read by an AI from the text of the patent and traced before it was taken.
