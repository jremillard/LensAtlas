# Endoscope objective, 2 elements, 1 mm, f/7.88

- lens: US5619380A/embodiment-1
- source: US5619380A
- example: Embodiment 1, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 7.88
- half_field_deg: 47.5
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by Olympus Optical Co. Ltd. from the patent "Objective optical system for
endoscopes". It has 2 elements with spherical surfaces only. The focal length is 1 mm at f/7.88,
with a half field of 47.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 47.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.16 | 1.51633 / 64.15 | element 1 |
| 2 | 1.0651 | 0.0995 | air |  |
| 3 | infinity | 0.0555 | air | stop |
| 4 | -2.6556 | 0.6035 | 1.883 / 40.78 | element 2 |
| 5 | -0.6447 | 1.345077 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |
| f_element1 | focal length of element 1 in air |  | -2.063 | mm | 0.0165 | printed | lens table of Embodiment 1 in text.md |
| f_element2 | focal length of element 2 in air |  | 0.8452 | mm | 0.00676 | printed | lens table of Embodiment 1 in text.md |
| ih | image height of the chief ray, magnitude | 47.5 deg | 0.7681 | mm | 0.0154 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
