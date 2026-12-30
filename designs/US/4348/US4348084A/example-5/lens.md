# Telephoto lens, 8 elements, 100 mm, f/2.8

- lens: US4348084A/example-5
- source: US4348084A
- example: Example 5, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2.8
- half_field_deg: 3.09
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Canon Kabushiki Kaisha from the patent "Tele-photographic lens of large aperture
ratio". It has 8 elements with spherical surfaces only. The focal length is 100 mm at f/2.8, with a
half field of 3.09 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.09 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.787 | 5.84 | 1.497 / 81.6 | element 1 |
| 2 | -169.35 | 0.13 | air |  |
| 3 | 37.296 | 5.58 | 1.497 / 81.6 | element 2 |
| 4 | -155.24 | 0.97 | air |  |
| 5 | -115.68 | 1.63 | 1.72047 / 34.6 | element 3 |
| 6 | 74.556 | 10.99 | air |  |
| 7 | 15.672 | 2.13 | 1.58913 / 61.1 | element 4 |
| 8 | 13.767 | 6.27 | air |  |
| 9 | -77.692 | 2.01 | 1.7552 / 27.5 | element 5 |
| 10 | -21.975 | 0.88 | 1.6134 / 43.8 | element 6 |
| 11 | 28.891 | 9.59 | air |  |
| 12 | 56.621 | 0.75 | 1.7725 / 49.6 | element 7 |
| 13 | 19.999 | 2.33 | 1.6175 / 55 | element 8 |
| 14 | -81.517 | 38.346277 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.5 | printed | lens table of Example 5 in text.md |
| bf | paraxial focus from the last surface of the table |  | 38.55 | mm | 0.25 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The focal length from the table is 0.4 % below the printed one, and the back focus 0.2 mm shorter.
  The printed total length of 87.65 is right, so no space is misprinted. The numbers are kept as
  printed.
