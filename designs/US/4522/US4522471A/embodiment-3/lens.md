# Adapter lens, 3 elements, 100 mm

- lens: US4522471A/embodiment-3
- source: US4522471A
- example: Embodiment 3, in text.md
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
- Field: image heights up to 13.458.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 8.411 | air | stop |
| 2 | 47.4856 | 3.3644 | 1.64769 / 33.8 | element 1 |
| 3 | infinity | 9.1478 | air |  |
| 4 | -48.917 | 4.3722 | 1.72825 / 28.46 | element 2 |
| 5 | 48.917 | 7.5075 | air |  |
| 6 | 131.8984 | 4.2055 | 1.6968 / 55.52 | element 3 |
| 7 | -39.7164 | 2.5233 | air |  |
| 8 | infinity | 23.5508 | 1.51633 / 64.15 |  |
| 9 | infinity | 76.740423 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 73.32 | mm | 0.587 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- The back focus fB =  is measured from surface 7 with the glass block taken as air of the same
  optical length. The table gives 94.795.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints an object point of 841.0995 (about 1.19 diopters) without saying on which side
  it is. The back focus it prints is that for an object at infinity, so the object is at infinity
  here.
