# Reproduction lens, 3 elements, 180 mm, f/10

- lens: US5204780A/embodiment-11
- source: US5204780A
- example: Embodiment 11, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 180
- f_number: 10
- half_field_deg: 22.6
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Minolta Camera Kabushiki Kaisha from the patent "Lens system for a copying
machine". It has 3 elements with spherical surfaces only. The focal length is 180 mm at f/10, with a
half field of 22.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.19 | 7.7 | 1.8205 / 43 | element 1 |
| 2 | 152.57 | 3.8 | air |  |
| 3 | -909.8 | 2 | 1.584 / 31 | element 2 |
| 4 | 31.56 | 18.44 | air |  |
| 5 | 198.1 | 5 | 1.4914 / 57.8 | element 3 |
| 6 | -142.54 | 144.537903 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 180 | mm | 0.72 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Corrected on 2026-12-30: the Abbe number of surface 5 is 57.8, not 47.8. The patent prints 47.8.
  The other lenses of this patent print 57.8 for the same index. Of 36 patents in LensAtlas with
  this index, 33 print an Abbe number within 0.25 of 57.8. The focus for blue and red light (486 and
  656 nm) then differs by 0.31 % of the focal length instead of 0.56 %.
