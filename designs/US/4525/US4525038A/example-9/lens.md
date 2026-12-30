# Fisheye lens, 6 elements, 15.8572 mm, f/4

- lens: US4525038A/example-9
- source: US4525038A
- example: Example 9, in text.md
- type: fisheye lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.8572
- f_number: 4
- half_field_deg: 75.05
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 6 elements with spherical surfaces
only. The focal length is 15.8572 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 3.3 behind surface 10, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.2 | 1.6 | 1.62041 / 60.33 | element 1 |
| 2 | 17.7 | 13.05 | air |  |
| 3 | 87 | 1.4 | 1.713 / 53.83 | element 2 |
| 4 | 14.15 | 18.56 | air |  |
| 5 | 17.5 | 1.75 | 1.69981 / 34.68 | element 3 |
| 6 | 29.83 | 0.7 | air |  |
| 7 | 28 | 2.07 | 1.69981 / 34.68 | element 4 |
| 8 | 80.8 | 4.85 | air |  |
| 9 | infinity | 1 | 1.54 / 60 |  |
| 10 | infinity | 5.42 | air |  |
| 11 | 51 | 3.608 | 1.4863 / 81.81 | element 5 |
| 12 | -8.45 | 1.3 | 1.7618 / 26.95 | element 6 |
| 13 | -17.5 | 37.070713 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.8572 | mm | 0.0634 | printed | lens table of Example 9 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.0826 | mm | 0.148 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 3.3 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 150.1 degrees.
- The minus sign of the last radii is lost in the text (examples 4 and 8 have it). With it the
  printed focal length and image distance come out.
- d2 is printed as "13.-5", with one unreadable digit. 13.05 fits the printed focal length and image
  distance best.
