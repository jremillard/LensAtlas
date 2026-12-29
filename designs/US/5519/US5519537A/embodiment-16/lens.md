# Projection lens, 5 elements, 135 mm, f/5.6

- lens: US5519537A/embodiment-16
- source: US5519537A
- example: Embodiment 16, in text.md
- type: projection lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 135
- f_number: 5.6
- half_field_deg: 21.39
- magnification: -0.0316
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Mitsubishi Denki Kabushiki Kaisha from the patent "Retrofocus projection lens".
It has 5 elements with spherical surfaces only. The focal length is 135 mm at f/5.6, with a half
field of 21.39 degrees. It is used at a magnification of -0.0316.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 4296.358 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 21.39 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 189.4477 | 3 | 1.622994 / 58.12 | element 1 |
| 2 | 57.74626 | 61.53 | air |  |
| 3 | 84.85876 | 7 | 1.639803 / 34.57 | element 2 |
| 4 | -229.8589 | 16.65 | air |  |
| 5 | infinity | 11.35 | air | stop |
| 6 | -66.41267 | 8 | 1.784715 / 25.7 | element 3 |
| 7 | 166.8175 | 7.17 | air |  |
| 8 | -112.308 | 6 | 1.622994 / 58.12 | element 4 |
| 9 | -65.83923 | 0.3 | air |  |
| 10 | 626.8447 | 7 | 1.677901 / 55.52 | element 5 |
| 11 | -77.04755 | 200.1728 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 135 | mm | 0.54 | printed | lens table of Embodiment 16 in text.md |
| f_element1 | focal length of element 1 in air |  | -133.96 | mm | 1.07 | printed | lens table of Embodiment 16 in text.md |
| f_element2 | focal length of element 2 in air |  | 97.06 | mm | 0.776 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints the magnification of the projection, 31.65, but no object distance. The object
  distance and the last thickness are calculated from it.
