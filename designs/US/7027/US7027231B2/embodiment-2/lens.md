# Endoscope objective, 3 elements, 0.5 mm, f/3.06

- lens: US7027231B2/embodiment-2
- source: US7027231B2
- example: Embodiment 2, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5
- f_number: 3.06
- half_field_deg: 59.03
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Fujinon Corporation from the patent "Endoscope objective lens". It has 3
elements with spherical surfaces only. The focal length is 0.5 mm at f/3.06, with a half field of
59.03 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 10 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.035 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus of
  the object at this distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.335 | 1.9068 / 21.2 | element 1 |
| 2 | 1.172 | 0.393 | air |  |
| 3 | infinity | 0.67 | 1.883 / 40.9 | element 2, stop |
| 4 | -0.753 | 0.167 | air |  |
| 5 | 1.339 | 1.3621 | 1.883 / 40.9 | element 3 |
| 6 | infinity | -0.000012 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
