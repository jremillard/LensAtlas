# Reproduction lens, 5 elements, 100 mm, f/4

- lens: US5731915A/embodiment-1
- source: US5731915A
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 4
- half_field_deg: 21.3
- magnification: -0.112
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/4, with a half field of 21.3
degrees. It is used at a magnification of -0.112.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 955.7778 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.3 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.666 | 8.71 | 1.81184 / 33.3 | element 1 |
| 2 | 114.357 | 0.51 | air |  |
| 3 | 31.838 | 9.89 | 1.77621 / 49.6 | element 2 |
| 4 | 97.729 | 2.69 | 1.81263 / 25.4 | element 3 |
| 5 | 21.727 | 11.47 | air |  |
| 6 | infinity | 13.65 | air | stop |
| 7 | -24.662 | 6.15 | 1.7918 / 26 | element 4 |
| 8 | -32.78 | 0.54 | air |  |
| 9 | -833.926 | 9.73 | 1.62286 / 60.3 | element 5 |
| 10 | -45.946 | 67.08181 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.112 but no object distance. The object distance and the
  last thickness are calculated from it.
