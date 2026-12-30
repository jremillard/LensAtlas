# Laser scanning lens, 6 elements, 151.048 mm, f/5.5

- lens: US5055663A/example-2
- source: US5055663A
- example: Example 2, in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 151.048
- f_number: 5.5
- half_field_deg: 20
- wavelength_um: 0.5876
- reading: program

## Description

A laser scanning lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Optical scanning
system and method for adjusting thereof". It has 6 elements with spherical surfaces only. The focal
length is 151.048 mm at f/5.5, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 95.616 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.34 | 13 | 1.52177 | element 1 |
| 2 | -121.192 | 13.827 | air |  |
| 3 | -110.436 | 25.544 | 1.80593 | element 2 |
| 4 | -104.556 | 1.5 | air |  |
| 5 | -377.192 | 19.879 | 1.80593 | element 3 |
| 6 | -182.574 | 1.5 | air |  |
| 7 | 877.192 | 19.754 | 1.80593 | element 4 |
| 8 | -571.536 | 1.5 | air |  |
| 9 | 209.881 | 35 | 1.80593 | element 5 |
| 10 | 343.339 | 1.5 | air |  |
| 11 | 166.824 | 40 | 1.80593 | element 6 |
| 12 | 120.312 | 125.021882 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 151.048 | mm | 0.604 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
