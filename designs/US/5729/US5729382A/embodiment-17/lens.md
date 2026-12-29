# Eyepiece, 8 elements, 41.67 mm

- lens: US5729382A/embodiment-17
- source: US5729382A
- example: Embodiment 17
- type: eyepiece
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 41.67
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Olympus Optical Co., Ltd. from the patent "Large exit-pupil stereoscopic microscope".
It has 8 elements with spherical surfaces only. The focal length is 41.67 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: 25 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 15.
- Field: not given.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -998.78475 | 6 | 1.816 / 46.6 | element 1 |
| 2 | 320.83665 | 4.150449 | 1.84666 / 23.8 | element 2 |
| 3 | 868.10816 | 3 | air |  |
| 4 | 88.56845 | 7.538481 | 1.7495 / 35.3 | element 3 |
| 5 | -48.63474 | 3.097683 | air |  |
| 6 | -37.08448 | 6 | 1.84666 / 23.8 | element 4 |
| 7 | infinity | 60 | 1.79952 / 42.2 |  |
| 8 | infinity | 11 | 1.72916 / 54.7 | element 5 |
| 9 | -63.87457 | 0.5 | air |  |
| 10 | 58.80763 | 10.838736 | 1.62041 / 60.3 | element 6 |
| 11 | -498.24996 | 0.5 | air |  |
| 12 | 33.10588 | 16.542474 | 1.6425 / 58.4 | element 7 |
| 13 | -79.65138 | 8.237983 | 1.84666 / 23.8 | element 8 |
| 14 | 18.22809 | 8.84728 | air | to the paraxial focus |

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
