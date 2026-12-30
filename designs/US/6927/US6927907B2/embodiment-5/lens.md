# Eyepiece, 5 elements, 19.33 mm

- lens: US6927907B2/embodiment-5
- source: US6927907B2
- example: Embodiment 5, in text.md
- type: eyepiece
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 19.33
- f_number: not given
- half_field_deg: 11.55
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by PENTAX Corporation from the patent "Viewing device". It has 5 elements with spherical
surfaces only. The focal length is 19.33 mm, with a half field of 11.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 11.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 16.5 | air | pupil of the eye, stop |
| 2 | 42 | 1.7 | 1.74077 / 27.8 | element 1 |
| 3 | 16.5 | 7.5 | 1.58913 / 61.2 | element 2 |
| 4 | -22 | 1.5 | air |  |
| 5 | 53 | 4.5 | 1.49176 / 57.4 | element 3 |
| 6 | -39 | 11.89 | air |  |
| 7 | infinity | 3.8 | 1.51633 / 64.1 | element 4 |
| 8 | -35 | 3.8 | 1.51633 / 64.1 | element 5 |
| 9 | infinity | -2.129658 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 19.33 | mm | 0.0773 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table runs from the eye to the reticle. The reticle is on the curved cemented surface inside
  the glass plate, close to the calculated focus.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
