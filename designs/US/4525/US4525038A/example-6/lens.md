# Fisheye lens, 5 elements, 15.9338 mm, f/4

- lens: US4525038A/example-6
- source: US4525038A
- example: Example 6, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 15.9338
- f_number: 4
- half_field_deg: 77.8
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 15.9338 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 8.8 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 77.8 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.28 | 1.325 | 1.62041 / 60.33 | element 1 |
| 2 | 18.177 | 11.834 | air |  |
| 3 | 137.3 | 1.704 | 1.623 / 58.06 | element 2 |
| 4 | 13.44 | 17.798 | air |  |
| 5 | 15.3 | 3.1998 | 1.6668 / 33.01 | element 3 |
| 6 | 65 | 10.65 | air |  |
| 7 | 47 | 3.503 | 1.51821 / 65.05 | element 4 |
| 8 | -8 | 2.65 | 1.80518 / 25.43 | element 5 |
| 9 | -17.77 | 37.045685 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 15.9338 | mm | 0.0637 | printed | lens table of Example 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.0463 | mm | 0.148 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 8.8 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 155.6 degrees.
- The minus sign of the last radii is lost in the text (examples 4 and 8 have it). With it the
  printed focal length and image distance come out.
