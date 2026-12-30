# Fisheye lens, 5 elements, 15.8037 mm, f/4

- lens: US4525038A/example-2
- source: US4525038A
- example: Example 2, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.8037
- f_number: 4
- half_field_deg: 76.7
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 15.8037 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.9 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.021 | 1.41 | 1.6935 / 53.33 | element 1 |
| 2 | 18.328 | 12.487 | air |  |
| 3 | 125 | 1.77 | 1.6209 / 60.31 | element 2 |
| 4 | 14.098 | 18.429 | air |  |
| 5 | 16.868 | 3.424 | 1.7205 / 34.61 | element 3 |
| 6 | 71.418 | 11.18 | air |  |
| 7 | 49.344 | 3.625 | 1.4863 / 81.81 | element 4 |
| 8 | -8.2224 | 1.96 | 1.7618 / 26.95 | element 5 |
| 9 | -17.321 | 36.998286 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.8037 | mm | 0.0632 | printed | lens table of Example 2 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.0002 | mm | 0.148 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 8.9 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 153.4 degrees.
- The minus sign of the last radii is lost in the text (examples 4 and 8 have it). With it the
  printed focal length and image distance come out.
- n4 is printed as 1.4873. With 1.4863, as in example 3 with the same glass (Abbe number 81.81), the
  printed focal length and image distance come out.
