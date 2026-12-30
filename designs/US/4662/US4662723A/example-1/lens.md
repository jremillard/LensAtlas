# Zoom lens, 11 elements, 48.32 mm, f/2.8

- lens: US4662723A/example-1
- source: US4662723A
- example: numerical data in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 48.32
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Flare stop for a large aperture ratio zoom
lens system". It has 11 elements with spherical surfaces only. The focal length is 48.32 mm at
f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 136.9 | 4.3 | 1.8044 | element 1 |
| 2 | 493.22 | 0.1 | air |  |
| 3 | 102.53 | 2.3 | 1.7995 | element 2 |
| 4 | 23.1 | 10.36 | air |  |
| 5 | -191 | 1.9 | 1.6127 | element 3 |
| 6 | 38.98 | 1.58 | air |  |
| 7 | 35.87 | 4.9 | 1.8044 | element 4 |
| 8 | 490.18 | 0.8 | air |  |
| 9 | 52.693 | 3.2 | 1.6968 | element 5 |
| 10 | -150.595 | 2.7 | air |  |
| 11 | 32.996 | 6.95 | 1.6968 | element 6 |
| 12 | -25.5 | 3.51 | 1.7432 | element 7 |
| 13 | -109.82 | 2.57 | air |  |
| 14 | -38.396 | 1.93 | 1.7495 | element 8 |
| 15 | 39.54 | 1.8 | air |  |
| 16 | 226.35 | 1.69 | 1.80518 | element 9 |
| 17 | 40.176 | 1.79 | air |  |
| 18 | -89.4 | 2.31 | 1.6779 | element 10 |
| 19 | -34.09 | 0.1 | air |  |
| 20 | 208.858 | 3.8 | 1.51633 | element 11 |
| 21 | -26.8 | 51.14295 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 48.32 | mm | 0.193 | printed | numerical data in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the variable space l only for the long focal length end, 0.8 mm; the number for
  the short end (28.99 mm) is missing in the text. A space of 31.05 mm there gives 28.99 mm.
- The patent prints no Abbe numbers. The lens is nearly the same as embodiment 4 of US4603948A,
  which prints them.
- The patent is about a flare stop that moves behind the lens during zooming.
- The table was read by an AI from the text of the patent and traced before it was taken.
