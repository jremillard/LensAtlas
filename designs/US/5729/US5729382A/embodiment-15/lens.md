# Eyepiece, 7 elements, 41.67 mm

- lens: US5729382A/embodiment-15
- source: US5729382A
- example: Embodiment 15
- type: eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.67
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Large exit-pupil stereoscopic microscope".
It has 7 elements with spherical surfaces only. The focal length is 41.67 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: 32 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 15.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -393.39352 | 10 | 1.48749 / 70.2 | element 1 |
| 2 | 1065.13991 | 3 | air |  |
| 3 | 53.43526 | 8.364285 | 1.72916 / 54.7 | element 2 |
| 4 | -188.98746 | 9.339455 | air |  |
| 5 | -30.8101 | 4 | 1.76182 / 26.6 | element 3 |
| 6 | 821.18509 | 18.908563 | 1.816 / 46.6 | element 4 |
| 7 | -44.36187 | 11.349575 | air |  |
| 8 | 96.37447 | 9.255946 | 1.85026 / 32.3 | element 5 |
| 9 | -123.37158 | 0.5 | air |  |
| 10 | 29.92467 | 15.282176 | 1.48749 / 70.2 | element 6 |
| 11 | -38.30857 | 3 | 1.84666 / 23.8 | element 7 |
| 12 | 34.06918 | 9.99989 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 41.67 | mm | 0.167 | printed | table or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
- Stop: it is the exit pupil of the eyepiece, at the eye relief.
- Aperture: it is the exit pupil of the eyepiece.
