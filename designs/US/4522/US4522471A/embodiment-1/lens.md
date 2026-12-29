# Adapter lens, 3 elements, 100 mm

- lens: US4522471A/embodiment-1
- source: US4522471A
- example: Embodiment 1, in text.md
- type: adapter lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An adapter lens by Olympus Optical Co., Ltd. from the patent "Adapter lens system for use with
photographic cameras". It has 3 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 13.461.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.4128 | air | stop |
| 2 | 40.0974 | 5.0477 | 1.60342 / 38.01 | element 1 |
| 3 | infinity | 7.2199 | air |  |
| 4 | -52.2462 | 2.3556 | 1.68893 / 31.08 | element 2 |
| 5 | 40.1509 | 8.9327 | air |  |
| 6 | 111.5114 | 5.0477 | 1.62041 / 60.27 | element 3 |
| 7 | -38.505 | 2.5239 | air |  |
| 8 | infinity | 23.5559 | 1.51633 / 64.15 |  |
| 9 | infinity | 76.78813 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 66.45 | mm | 0.532 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- The back focus fB =  is measured from surface 7 with the glass block taken as air of the same
  optical length. The table gives 94.847.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an object point of 841.284 (about 1.19 diopters) without saying on which side it
  is. The back focus it prints is that for an object at infinity, so the object is at infinity here.
