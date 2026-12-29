# Projection lens, 6 elements, 192.55 mm, f/8.5

- lens: US4753523A/embodiment-3
- source: US4753523A
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 192.55
- f_number: 8.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: 0.2

## Description

A projection lens by Nippon Kogaku K. K. from the patent "Low magnification projection objective
lens". It has 6 elements with spherical surfaces only. The focal length is 192.55 mm at f/8.5, at a
magnification of 0.2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of 999 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.78 | 10.87 | 1.6935 / 53.76 | element 1 |
| 2 | -69.619 | 4.3 | 1.74443 / 49.46 | element 2 |
| 3 | -112.636 | 2.55 | air |  |
| 4 | -88.472 | 2.7 | 1.75692 / 31.7 | element 3 |
| 5 | 87.191 | 30.35 | air |  |
| 6 | -20 | 2.3 | 1.744 / 45.1 | element 4 |
| 7 | 157.302 | 9.4 | 1.56384 / 60.8 | element 5 |
| 8 | -28.811 | 71.25 | air |  |
| 9 | 136.414 | 10 | 1.79631 / 41 | element 6 |
| 10 | -422.246 | 56.87 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 192.55 | mm | 0.77 | printed | lens table of Embodiment 3 in text.md |
| m | magnification, absolute value, object at the given distance |  | 0.2 |  | 0.05 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The surfaces are counted from the image side, that is from the screen, as in the patent. The
  object of this table is therefore the screen, 999.0 mm in front of surface 1, and its image lies
  on the part to be examined, at the printed working distance. The printed magnification is 5; from
  the screen to the part it is 1/5.
- Stop: the text says of the first embodiment that the diaphragm is near the first lens unit,
  without a position.
