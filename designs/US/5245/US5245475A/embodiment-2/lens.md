# Endoscope objective, 7 elements, 10 to 19.048 mm, f/4.91

- lens: US5245475A/embodiment-2
- source: US5245475A
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 10 to 19.048
- f_number: 4.91
- half_field_deg: not given
- magnification: -0.0226 to -0.0452
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Imaging optical system for
endoscopes". It has 7 elements with spherical surfaces only. The focal length is 10 to 19.048 mm at
f/4.91. It is used at a magnification of -0.0226 to -0.0452. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 443.1642 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | F-number | half field (deg) | d5 | d8 | d16 |
|---|---|---|---|---|---|---|
| 1 | 10 | 4.913 | not given | 1.615 | 2.901 | 6.026392 |
| 2 | 19.048 | 4.913 | not given | 4.028 | 0.487 | 6.029083 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4432 | 1.51633 / 64.15 |  |
| 2 | infinity | 1.3029 | air |  |
| 3 | 5.4621 | 0.6869 | 1.56384 / 60.69 | element 1 |
| 4 | -5.4621 | 0.3545 | 1.60342 / 38.01 | element 2 |
| 5 | infinity | d5 | air |  |
| 6 | -2.985 | 0.6515 | 1.883 / 40.78 | element 3 |
| 7 | -1.7639 | 0.3545 | 1.63854 / 55.38 | element 4 |
| 8 | 4.8242 | d8 | air |  |
| 9 | infinity | 1.1522 | 1.62299 / 58.14 | element 5 |
| 10 | -6.0277 | 0.6204 | air |  |
| 11 | 4.1898 | 2.1715 | 1.51633 / 64.15 | element 6 |
| 12 | -9.2016 | 1.1984 | air |  |
| 13 | -4.1943 | 0.4432 | 1.84666 / 23.78 | element 7 |
| 14 | -18.0779 | 1.653 | air |  |
| 15 | infinity | 0.4432 | 1.51633 / 64.15 |  |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 19.048 | mm | 0.0762 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The object distance is printed. The magnification and the last thickness are calculated from it.
