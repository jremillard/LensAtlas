# Zoom lens, 6 elements, 39.46 to 40.53 mm, f/4

- lens: US4974948A/table-8
- source: US4974948A
- example: Table 8, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 39.46 to 40.53
- f_number: 4
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program
- magnification: -0.112 to -0.224

## Description

A zoom lens by Asahi Kogaku-Kogyo Kabushiki Kaisha from the patent "Optical device for varying
magification". It has 6 elements with spherical surfaces only. The focal length is 39.46 to 40.53 mm
at f/4, at a magnification of -0.112 to -0.224. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), see the notes. The Abbe number is that of the d
  line.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | F-number | half field (deg) | object distance | magnification | d9 |
|---|---|---|---|---|---|---|
| 1 | 39.46 | 4 | not given | 375.4 | -0.112 | 0.79 |
| 2 | 39.98 | 4 | not given | 261.01 | -0.168 | 3.58 |
| 3 | 40.53 | 4 | not given | 203.81 | -0.224 | 6.38 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.717 | 3.3 | 1.80922 / 39.6 | element 1 |
| 2 | 44.584 | 0.1 | air |  |
| 3 | 13.021 | 4 | 1.80401 / 42.2 | element 2 |
| 4 | 35.487 | 1.1 | 1.81265 / 25.4 | element 3 |
| 5 | 8.492 | 9.97 | air |  |
| 6 | -9.272 | 1.7 | 1.81265 / 25.4 | element 4 |
| 7 | -13.237 | 0.2 | air |  |
| 8 | -51.595 | 3.57 | 1.73234 / 54.7 | element 5 |
| 9 | -15.129 | d9 | air |  |
| 10 | -80.319 | 2.5 | 1.71615 / 53.8 | element 6 |
| 11 | -51.176 | 25.28 | air |  |
| 12 | infinity | 0.7 | 1.51825 / 64.1 |  |
| 13 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.46 | mm | 0.158 | printed | lens table of Table 8 in text.md |
| m_1 | magnification, absolute value, object at the given distance | position 1 | 0.112 |  | 0.00112 | printed | lens table of Table 8 in text.md |
| f_2 | focal length | position 2 | 39.98 | mm | 0.16 | printed | lens table of Table 8 in text.md |
| m_2 | magnification, absolute value, object at the given distance | position 2 | 0.168 |  | 0.00168 | printed | lens table of Table 8 in text.md |
| f_3 | focal length | position 3 | 40.53 | mm | 0.162 | printed | lens table of Table 8 in text.md |
| m_3 | magnification, absolute value, object at the given distance | position 3 | 0.224 |  | 0.00224 | printed | lens table of Table 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object: the distances are the printed lA. With them the printed magnifications follow.
- The glass plate at the end, surfaces 12 and 13, stands on the light receiving surface.
- Index: The text says that the refractive index of this example is at the e line; for the other
  examples it names the d line.
