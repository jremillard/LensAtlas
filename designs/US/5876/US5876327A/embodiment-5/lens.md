# Camera lens for endoscopes, 6 elements, 24.916 mm

- lens: US5876327A/embodiment-5
- source: US5876327A
- example: Embodiment 5 in text.md
- type: camera lens for endoscopes
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.916
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens for endoscopes by Olympus Optical Co., Ltd. from the patent "Imaging apparatus for
endoscopes". It has 6 elements and 1 aspheric surface. The focal length is 24.916 mm.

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
| 1 | infinity | 1.05 | 1.51633 / 64.14 |  |
| 2 | infinity | 9.8 | 1.7725 / 49.6 |  |
| 3 | infinity | 1 | 1.56384 / 60.7 | element 1 |
| 4 | 989 | 0.95 | air | asphere |
| 5 | infinity | 1 | air | stop |
| 6 | 6.313 | 2 | 1.8061 / 40.92 | element 2 |
| 7 | 9.608 | 2.4 | air |  |
| 8 | -15.401 | 1.6 | 1.64769 / 33.79 | element 3 |
| 9 | 5.922 | 1.14 | air |  |
| 10 | infinity | 1.66 | air |  |
| 11 | 15.401 | 2.6 | 1.71999 / 50.22 | element 4 |
| 12 | -33.158 | 6.84 | air |  |
| 13 | 25.441 | 2.3 | 1.64769 / 33.79 | element 5 |
| 14 | 9.231 | 4.1 | 1.51633 / 64.14 | element 6 |
| 15 | -16.01 | 18.63181 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 4 | 0 | 4.3568E-04 | -7.4319E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.916 | mm | 0.0997 | printed | Embodiment 5 in text.md |
| f_front | focal length of the fixed group | surfaces 6 to 12 | 147.902 | mm | 0.444 | printed | numerical data of embodiment 5 in text.md |
| f_focus | focal length of the focusing group | surfaces 13 to 15 | 23.915 | mm | 0.072 | printed | numerical data of embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The asphere on the glass cover is there to cancel the spherical aberration of the endoscope in
  front. So this lens alone is not sharp at a large opening; at small ones it is.
- The lens stands behind the eyepiece of an endoscope and forms its picture on the image sensor of a
  video camera.
- Surfaces 1 to 4 are the sealed glass cover, surface 5 is the variable stop, surfaces 6 to 12 are
  the fixed imaging lens group and surfaces 13 to 15 are the focusing group.
- The patent prints -147.902 for the focal length of the fixed group; the table gives +147.910. The
  two other printed focal lengths follow, so the minus sign is taken for a misprint.
- The printed total focal length 24.916 is that of the lenses behind the stop; with the glass cover
  it is 24.938.
- The table was read by an AI from the text of the patent and traced before it was taken.
