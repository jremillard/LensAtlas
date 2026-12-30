# Endoscope objective, 2 elements, 0.955 mm

- lens: US4415240A/example-1
- source: US4415240A
- example: Example 1, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.955
- f_number: not given
- half_field_deg: 58
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Illumination optical system for
an endoscope". It has 2 elements with spherical surfaces only. The focal length is 0.955 mm, with a
half field of 58 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 58.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5 | 0.9 | 1.8061 | element 1 |
| 2 | -1.3 | 0.1 | air |  |
| 3 | 5 | 0.7 | 1.8061 | element 2 |
| 4 | -2.3 | 0 | air |  |
| 5 | infinity | 3 | 1.62 |  |
| 6 | infinity | -1.364515 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.955 | mm | 0.006 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This is the illumination lens of an endoscope. The light comes from a fiber bundle and leaves
  through the lens. The last element is a glass rod (mono-fiber), 1.6 mm in diameter.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
