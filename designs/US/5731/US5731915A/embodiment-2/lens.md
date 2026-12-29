# Reproduction lens, 5 elements, 100 mm, f/3

- lens: US5731915A/embodiment-2
- source: US5731915A
- example: Embodiment 2, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3
- half_field_deg: 17.8
- magnification: -0.11
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/3, with a half field of 17.8
degrees. It is used at a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 967.7403 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.8 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.003 | 7.76 | 1.81184 / 33.3 | element 1 |
| 2 | 139.026 | 0.52 | air |  |
| 3 | 32.966 | 12.94 | 1.77621 / 49.6 | element 2 |
| 4 | 180.898 | 2.53 | 1.79176 / 26.2 | element 3 |
| 5 | 22.082 | 13.02 | air |  |
| 6 | infinity | 13.91 | air | stop |
| 7 | -23.72 | 4.51 | 1.92772 / 21.4 | element 4 |
| 8 | -30.354 | 0.42 | air |  |
| 9 | -519.238 | 13.24 | 1.71616 / 53.9 | element 5 |
| 10 | -48.226 | 61.14533 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.11 but no object distance. The object distance and the last
  thickness are calculated from it.
