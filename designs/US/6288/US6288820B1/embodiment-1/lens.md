# Reproduction lens, 4 elements, 100 mm, f/6

- lens: US6288820B1/embodiment-1
- source: US6288820B1
- example: Embodiment 1, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: 6
- half_field_deg: 20
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image scanning lens having four
lens elements and an image scanning unit that uses it". It has 4 elements with spherical surfaces
only. The focal length is 100 mm at f/6, with a half field of 20 degrees. It is used at a
magnification of -0.189.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 637.3689 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.68 | 12.6 | 1.6413 / 55.5 | element 1 |
| 2 | 71.33 | 1.1 | air |  |
| 3 | -278.5 | 2.8 | 1.7231 / 29.5 | element 2 |
| 4 | 31.49 | 2.85 | air |  |
| 5 | infinity | 2.31 | air | stop |
| 6 | 57.54 | 11.41 | 1.7056 / 41.1 | element 3 |
| 7 | -57.54 | 5.54 | air |  |
| 8 | -19.7 | 9.19 | 1.5926 / 41 | element 4 |
| 9 | -37.37 | 75.18208 | air | to the image |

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
- The patent prints the magnification -0.18898 but no object distance. The object distance and the
  last thickness are calculated from it.
- Index: the patent says that the index is at the d line, but all 4 materials are known glasses or
  plastics that have this index at the e line (546.1 nm), and none fits the d line. For example,
  1.5926 is the glass or plastic with 1.58921 at the d line. So the line named in the patent is
  probably wrong. It is kept here as printed.
