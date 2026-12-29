# Reproduction lens, 4 elements, 1 mm, f/4

- lens: US4264139A/embodiment-4
- source: US4264139A
- example: Embodiment 4, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: -0.084

## Description

A reproduction lens by Olympus Optical Co., Ltd. from the patent "Lens system for facsimile". It has
4 elements with spherical surfaces only. The focal length is 1 mm at f/4, at a magnification of
-0.084.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 12.705412 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.43365 | 0.1398 | 1.72916 / 54.68 | element 1 |
| 2 | -22.28522 | 0.0524 | air |  |
| 3 | -0.82723 | 0.0367 | 1.62588 / 35.7 | element 2 |
| 4 | 0.35572 | 0.0743 | air |  |
| 5 | -241.3313 | 0.0393 | 1.53172 / 48.9 | element 3 |
| 6 | 0.45332 | 0.1258 | 1.6968 / 55.52 | element 4 |
| 7 | -0.57986 | 0.05 | air |  |
| 8 | infinity | 0.0437 | 1.51633 / 64.15 |  |
| 9 | infinity | 0.767512 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 4 in text.md |
| f_element2 | focal length of element 2 in air |  | -0.393 | mm | 0.006 | printed | lens table of Embodiment 4 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.084 |  | 0.00084 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent does not print the object distance. It was calculated from the printed magnification of
  -0.084.
