# Zoom lens, 11 elements, 18.623 to 28.78 mm, f/3.45 to 5.12

- lens: US5007719A/embodiment-1
- source: US5007719A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 18.623 to 28.78
- f_number: 3.45 to 5.12
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Varifocal imaging optical system having
moire eliminating function". It has 11 elements with spherical surfaces only. The focal length is
18.623 to 28.78 mm at f/3.45 to 5.12. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the paraxial image of the object, which agrees with the printed distance fB (3.8) to
  0.01.

| position | focal length | object distance | F-number | d7 | d9 | d13 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 18.623 | -500 | 3.45 | 1.1 | 0.348 | 4.192 | 3.799809 |
| 2 | 28.78 | -500 | 5.12 | 0.507 | 4.633 | 0.5 | 3.799747 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | air | stop |
| 2 | infinity | 1 | 1.51633 / 64.15 | element 1 |
| 3 | infinity | 3.5 | air |  |
| 4 | infinity | 1 | 1.51633 / 64.15 | element 2 |
| 5 | infinity | 3.2 | air |  |
| 6 | infinity | 1 | 1.79952 / 42.24 | element 3 |
| 7 | infinity | d7 | air |  |
| 8 | 10.7948 | 3.07 | 1.51633 / 64.15 | element 4 |
| 9 | 24.0284 | d9 | air |  |
| 10 | infinity | 7.46 | 1.54869 / 45.55 | element 5 |
| 11 | infinity | 1 | air |  |
| 12 | -18.3118 | 0.8 | 1.883 / 40.78 | element 6 |
| 13 | 17.2749 | d13 | air |  |
| 14 | infinity | 2.827 | 1.72916 / 54.68 | element 7 |
| 15 | -14.8762 | 0.2 | air |  |
| 16 | 37.9947 | 2.5 | 1.72916 / 54.68 | element 8 |
| 17 | -72.0119 | 0.2 | air |  |
| 18 | 9.3403 | 2.9503 | 1.72916 / 54.68 | element 9 |
| 19 | 34.9521 | 0.97 | 1.84666 / 23.78 | element 10 |
| 20 | 10.7435 | 1.87 | air |  |
| 21 | infinity | 10.5 | 1.54869 / 45.55 | element 11 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.623 | mm | 0.0745 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 28.78 | mm | 0.115 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object: the patent prints no distance. With an object 500 behind surface 1 (light which comes in
  slightly convergent, as from the eyepiece of an endoscope) the image falls on the printed distance
  fB, so this was taken, as for the other embodiments.
- The largest image height is 2.2 at the wide end and 3.18 at the long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
