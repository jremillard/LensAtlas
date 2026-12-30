# Fisheye lens, 5 elements, 15.9577 mm, f/4

- lens: US4525038A/example-1
- source: US4525038A
- example: Example 1, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.9577
- f_number: 4
- half_field_deg: 76.75
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 15.9577 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.8 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.75 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.995 | 1.37 | 1.6935 / 53.33 | element 1 |
| 2 | 18.8 | 12.233 | air |  |
| 3 | 147 | 1.762 | 1.62015 / 63.52 | element 2 |
| 4 | 13.896 | 18.398 | air |  |
| 5 | 16.3 | 3.308 | 1.7205 / 34.61 | element 3 |
| 6 | 63.8 | 10.88 | air |  |
| 7 | 46.974 | 3.62 | 1.4863 / 81.81 | element 4 |
| 8 | -7.93 | 0.01 | air |  |
| 9 | -7.95 | 2.41 | 1.7618 / 26.95 | element 5 |
| 10 | -17.3 | 37.149904 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.9577 | mm | 0.0638 | printed | lens table of Example 1 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.1541 | mm | 0.149 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 8.8 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 153.5 degrees.
- The minus sign of the last radii is lost in the text (examples 4 and 8 have it). With it the
  printed focal length and image distance come out.
