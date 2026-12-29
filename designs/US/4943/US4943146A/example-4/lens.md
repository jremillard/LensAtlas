# Reproduction lens, 6 elements, 1 mm, f/4.5

- lens: US4943146A/example-4
- source: US4943146A
- example: Example 4, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 4.5
- half_field_deg: not given
- magnification: -0.333
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Reading lens system". It
has 6 elements with spherical surfaces only. The focal length is 1 mm at f/4.5. It is used at a
magnification of -0.333.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 3.469891 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.476 | 0.065 | 1.66103 / 57.1 | element 1 |
| 2 | 1.264 | 0.002 | air |  |
| 3 | 0.238 | 0.066 | 1.66103 / 57.1 | element 2 |
| 4 | 0.3 | 0.038 | 1.72311 / 29.3 | element 3 |
| 5 | 0.166 | 0.327 | air |  |
| 6 | -0.259 | 0.038 | 1.72311 / 29.3 | element 4 |
| 7 | -0.508 | 0.064 | 1.66103 / 57.1 | element 5 |
| 8 | -0.276 | 0.002 | air |  |
| 9 | -15.407 | 0.056 | 1.66103 / 57.1 | element 6 |
| 10 | -0.777 | 0.912 | air |  |
| 11 | infinity | 0.013 | 1.51825 / 63.9 |  |
| 12 | infinity | 0.002854826 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification -0.333 but no object distance. The object distance and the
  last thickness are calculated from it.
