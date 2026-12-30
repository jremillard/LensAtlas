# Telephoto lens, 8 elements, 100 mm, f/4.5

- lens: US4904070A/example-4
- source: US4904070A
- example: Example 4, in text.md
- type: telephoto lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 4.5
- half_field_deg: 3.2
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Telephoto lens system". It
has 8 elements with spherical surfaces only. The focal length is 100 mm at f/4.5, with a half field
of 3.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 3.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.072 | 4.61 | 1.497 / 81.6 | element 1 |
| 2 | -51.503 | 2.3 | air |  |
| 3 | -45.9 | 0.74 | 1.7859 / 44.2 | element 2 |
| 4 | -415.271 | 0.26 | air |  |
| 5 | 22.772 | 3.44 | 1.43425 / 95 | element 3 |
| 6 | 97.851 | 12.08 | air |  |
| 7 | 30.633 | 0.9 | 1.6935 / 53.2 | element 4 |
| 8 | 10.344 | 3.85 | 1.48749 / 70.2 | element 5 |
| 9 | 121.197 | 7.53 | air |  |
| 10 | 296.177 | 1.28 | 1.80518 / 25.4 | element 6 |
| 11 | -28.276 | 0.77 | 1.66672 / 48.3 | element 7 |
| 12 | 14.937 | 16.27 | air |  |
| 13 | 15.898 | 1.28 | 1.58267 / 46.4 | element 8 |
| 14 | 21.369 | 21.596585 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 21.62 | mm | 0.0865 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
