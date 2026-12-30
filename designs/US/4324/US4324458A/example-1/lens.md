# Telephoto lens, 5 elements, 100 mm, f/5.6

- lens: US4324458A/example-1
- source: US4324458A
- example: Example 1 in text.md
- type: telephoto lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 5.6
- half_field_deg: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-objective lens with a movable
sub-group for focusing". It has 5 elements with spherical surfaces only. The focal length is 100 mm
at f/5.6, with a half field of 4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.5058 | 2.949 | 1.58913 / 61.1 | element 1 |
| 2 | -36.2942 | 0.912 | air |  |
| 3 | -33.4085 | 1.424 | 1.6727 / 32.1 | element 2 |
| 4 | -671.5298 | 23.725 | air |  |
| 5 | 8.9708 | 1.356 | 1.58913 / 61.1 | element 3 |
| 6 | 8.1227 | 2.749 | air |  |
| 7 | 41.4383 | 0.712 | 1.69895 / 30.1 | element 4 |
| 8 | 1156.5338 | 0.542 | 1.713 / 53.9 | element 5 |
| 9 | 25.6539 | 45.88802 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness of surface 2 is printed as 1.912. A single changed digit, 0.912, gives the printed
  focal length exactly and the same sharp rays as Example 2.
- Focusing: the two parts move apart at surface 6; the table is for a distant object.
- The table was read by an AI from the text of the patent and traced before it was taken.
