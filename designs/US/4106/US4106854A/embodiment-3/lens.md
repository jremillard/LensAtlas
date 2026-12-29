# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4106854A/embodiment-3
- source: US4106854A
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Photographic lens system having a large
aperture ratio". It has 6 elements with spherical surfaces only. The focal length is 100 mm at
f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 13.001 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 82.255 | 7.225 | 1.72342 / 37.95 | element 1 |
| 2 | 586.176 | 0.232 | air |  |
| 3 | 43.606 | 8.345 | 1.72342 / 37.95 | element 2 |
| 4 | 95.959 | 1.082 | air |  |
| 5 | 140.221 | 8.055 | 1.80518 / 25.43 | element 3 |
| 6 | 31.411 | 26.002 | air |  |
| 7 | -29.017 | 2.395 | 1.76182 / 26.55 | element 4 |
| 8 | -292.91 | 9.311 | 1.8061 / 40.92 | element 5 |
| 9 | -37.54 | 0.232 | air |  |
| 10 | 484.675 | 6.375 | 1.8061 / 40.92 | element 6 |
| 11 | -85.713 | 72.687245 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Aperture: the text gives F/1.8 for the lenses of this invention, not for this table alone.
- Stop: the text says that it is between the two negative meniscus components. The middle of the
  space is taken.
