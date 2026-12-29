# Converter lens, 3 elements, -58.982 mm

- lens: US4768868A/example-1
- source: US4768868A
- example: Example 1, in text.md
- type: converter lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -58.982
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program
- magnification: 1.554

## Description

A converter lens by Nippon Kogaku K. K. from the patent "Rear conversion lens". It has 3 elements
with spherical surfaces only. The focal length is -58.982 mm, at a magnification of 1.554.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at a distance of -24.092 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 21.63.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 159.219 | 2.3 | 1.59507 / 35.5 | element 1 |
| 2 | -12.048 | 0.1 | air |  |
| 3 | -18.078 | 1.12 | 1.86994 / 39.8 | element 2 |
| 4 | -772.607 | 1.5 | air |  |
| 5 | -8.835 | 0.9 | 1.86994 / 39.8 | element 3 |
| 6 | -12.179 | 31.523 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -58.982 | mm | 0.236 | printed | lens table of Example 1 in text.md |
| f_element1 | focal length of element 1 in air |  | 18.916 | mm | 0.151 | printed | lens table of Example 1 in text.md |
| f_element2 | focal length of element 2 in air |  | -21.294 | mm | 0.17 | printed | lens table of Example 1 in text.md |
| f_element3 | focal length of element 3 in air |  | -42.272 | mm | 0.338 | printed | lens table of Example 1 in text.md |
| m | magnification, absolute value, object at the given distance |  | 1.554 |  | 0.0155 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- With the first master lens (focal length 35, F/2.8) the whole has a focal length of 54.4, F/4.35
  and a field of 42.6 degrees.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object: this lens stands behind a master lens. Its object is the image of the master lens, 24.092
  behind surface 1, so the distance is negative.
