# Reproduction lens, 5 elements, 100 mm, f/3

- lens: US5731915A/embodiment-6
- source: US5731915A
- example: Embodiment 6, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3
- half_field_deg: 17.5
- magnification: -0.11
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/3, with a half field of 17.5
degrees. It is used at a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 972.556 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.411 | 7.62 | 1.80645 / 46.7 | element 1 |
| 2 | 97.436 | 0.95 | air |  |
| 3 | 29.028 | 9.36 | 1.71616 / 53.9 | element 2 |
| 4 | 104.74 | 2.43 | 1.69416 / 31.1 | element 3 |
| 5 | 19.622 | 10.12 | air |  |
| 6 | infinity | 15.05 | air | stop |
| 7 | -24.211 | 8.22 | 1.79191 / 25.7 | element 4 |
| 8 | -32.835 | 0.4 | air |  |
| 9 | 625.375 | 8.95 | 1.49845 / 81.6 | element 5 |
| 10 | -46.269 | 64.86614 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.11 but no object distance. The object distance and the last
  thickness are calculated from it.
