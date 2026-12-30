# Fisheye lens, 5 elements, 16.8633 mm, f/4

- lens: US4525038A/example-5
- source: US4525038A
- example: Example 5, in text.md
- type: fisheye lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.8633
- f_number: 4
- half_field_deg: 76.65
- wavelength_um: 0.5876
- reading: program

## Description

A fisheye lens from the patent "Fish eye lens system". It has 5 elements with spherical surfaces
only. The focal length is 16.8633 mm at f/4.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: 4 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56 | 1.2 | 1.62015 / 63.52 | element 1 |
| 2 | 20 | 12.5 | air |  |
| 3 | -370 | 1.8 | 1.4863 / 81.81 | element 2 |
| 4 | 13.8 | 17.85 | air |  |
| 5 | 16.4 | 3 | 1.70181 / 41.01 | element 3 |
| 6 | 65.7 | 4 | air |  |
| 7 | infinity | 1 | 1.518 / 60 |  |
| 8 | infinity | 6.45 | air |  |
| 9 | 57.5 | 3.7 | 1.53315 / 57.98 | element 4 |
| 10 | -8.25 | 2.65 | 1.80518 / 25.43 | element 5 |
| 11 | -18.4 | 37.041419 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.8633 | mm | 0.0675 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 37.0414 | mm | 0.148 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
- Stop: the patent prints dB = 4 and explains it as the distance from the surface before the stop.
- Field: a fisheye lens; the patent prints a full angle of at most 153.3 degrees.
- The minus sign of the last radii is lost in the text (examples 4 and 8 have it). With it the
  printed focal length and image distance come out.
- r3 is printed as 370. With -370 the printed focal length and image distance come out exactly, with
  370 they do not (17.01 and 35.89).
