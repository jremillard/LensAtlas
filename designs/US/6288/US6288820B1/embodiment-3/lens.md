# Reproduction lens, 4 elements, 100 mm, f/6

- lens: US6288820B1/embodiment-3
- source: US6288820B1
- example: Embodiment 3, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 23.6
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image scanning lens having four
lens elements and an image scanning unit that uses it". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/6, with a half field of 23.6 degrees. It is used at a
magnification of -0.189.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 627.3174 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23.6 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.82 | 12.69 | 1.5618 / 61.1 | element 1 |
| 2 | 75.78 | 1.77 | air |  |
| 3 | -130.62 | 2.13 | 1.6442 / 34.6 | element 2 |
| 4 | 33.84 | 2.46 | air |  |
| 5 | infinity | 1.78 | air | stop |
| 6 | 64.67 | 15.19 | 1.7762 / 49.6 | element 3 |
| 7 | -28.19 | 0.8 | air |  |
| 8 | -23.13 | 5.12 | 1.5434 / 47.2 | element 4 |
| 9 | -410.47 | 89.81675 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification -0.18898 but no object distance. The object distance and the
  last thickness are calculated from it.
- Index: the patent says that the index is at the d line, but all 4 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5434 is the glass or plastic with 1.54072 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
