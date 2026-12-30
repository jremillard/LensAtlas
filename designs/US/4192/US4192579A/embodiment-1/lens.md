# Camera lens, 4 elements, 1 mm, f/3.5

- lens: US4192579A/embodiment-1
- source: US4192579A
- example: Embodiment 1, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Olympus Optical Company Limited from the patent "Behind-stop type lens system for
photographic cameras". It has 4 elements with spherical surfaces only. The focal length is 1 mm at
f/3.5, with a half field of 32.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 32.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.2706 | 0.0665 | 1.7432 / 49.41 | element 1 |
| 2 | 0.6699 | 0.0268 | air |  |
| 3 | -2.4418 | 0.0379 | 1.64769 / 33.8 | element 2 |
| 4 | 0.2512 | 0.033 | air |  |
| 5 | 0.5771 | 0.0771 | 1.713 / 53.89 | element 3 |
| 6 | -0.3233 | 0.0241 | 1.51454 / 54.69 | element 4 |
| 7 | -9.5575 | 0.795619 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 0.57 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -0.35 | mm | 0.006 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Misprint corrected: the thickness of surface 1 is printed as 0.665 and taken as 0.0665. As
  printed, the focal length does not follow from the table. A program tried every single wrong
  digit, lost sign and shifted decimal point. This is the change that gives the printed focal length
  and the sharpest picture.
- Stop: it is behind the lens (the patent calls the lens a behind-stop type). The distance is not
  printed.
