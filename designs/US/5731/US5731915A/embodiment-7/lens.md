# Reproduction lens, 5 elements, 100 mm, f/3.5

- lens: US5731915A/embodiment-7
- source: US5731915A
- example: Embodiment 7, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 3.5
- half_field_deg: 16.5
- magnification: -0.11
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Readout lens". It has 5
elements with spherical surfaces only. The focal length is 100 mm at f/3.5, with a half field of
16.5 degrees. It is used at a magnification of -0.11.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 966.0255 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.5 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.786 | 6.48 | 1.81264 / 25.4 | element 1 |
| 2 | 193.797 | 3.23 | air |  |
| 3 | 32.444 | 13.14 | 1.77621 / 49.6 | element 2 |
| 4 | 1700.735 | 2.51 | 1.79176 / 26.2 | element 3 |
| 5 | 22.62 | 8.74 | air |  |
| 6 | infinity | 16.43 | air | stop |
| 7 | -21.789 | 4.58 | 1.79176 / 26.2 | element 4 |
| 8 | -28.632 | 0.5 | air |  |
| 9 | -242.286 | 8.86 | 1.71616 / 53.9 | element 5 |
| 10 | -40.985 | 70.78972 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.11 but no object distance. The object distance and the last
  thickness are calculated from it.
