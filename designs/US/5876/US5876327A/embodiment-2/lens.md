# Camera lens for endoscopes, 6 elements, 23.921 mm

- lens: US5876327A/embodiment-2
- source: US5876327A
- example: Embodiment 2 in text.md
- type: camera lens for endoscopes
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 23.921
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Imaging apparatus for
endoscopes". It has 6 elements and 1 aspheric surface. The focal length is 23.921 mm.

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
| 6 | 7.8549 | 2.9977 | 1.68893 / 31.08 | element 2 |
| 7 | -138.7952 | 2 | air |  |
| 8 | -14.047 | 1.8975 | 1.762 / 40.1 | element 3 |
| 9 | 6.7063 | 1.7 | air |  |
| 10 | -11.5108 | 1 | 1.78472 / 25.71 | element 4 |
| 11 | 11.1255 | 2.9519 | 1.72916 / 54.68 | element 5 |
| 12 | -10.7126 | 4.6085 | air |  |
| 13 | 19.8622 | 2.9431 | 1.72916 / 54.68 | element 6 |
| 14 | -27.2932 | 13.13 | air |  |
| 15 | infinity | 3.08 | 1.54814 / 45.78 |  |
| 16 | infinity | 0.05 | air |  |
| 17 | infinity | 1.6 | 1.514 / 74 |  |
| 18 | infinity | 1 | air |  |
| 19 | infinity | 0.75 | 1.51633 / 64.15 |  |
| 20 | infinity | 0.96 | air |  |
| 21 | infinity | -0.5953792 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.3568E-04 | -7.4319E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 23.921 | mm | 0.0957 | printed | Embodiment 2 in text.md |
| f_front | focal length of the fixed group | surfaces 6 to 12 | -150.056 | mm | 0.45 | printed | numerical data of embodiment 2 in text.md |
| f_focus | focal length of the focusing group | surfaces 13 to 14 | 16.192 | mm | 0.049 | printed | numerical data of embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere on the glass cover is there to cancel the spherical aberration of the endoscope in
  front. So this lens alone is not sharp at a large opening; at small ones it is.
- The lens stands behind the eyepiece of an endoscope and forms its picture on the image sensor of a
  video camera.
- Surfaces 1 to 4 are the sealed glass cover, surface 5 is the variable stop, surfaces 6 to 12 are
  the fixed imaging lens group and surfaces 13 to 14 are the focusing group.
- The table was read by an AI from the text of the patent and traced before it was taken.
