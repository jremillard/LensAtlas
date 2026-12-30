# Enlarger lens, 7 elements, 58.82 mm, f/6.5

- lens: US5311363A/embodiment-1
- source: US5311363A
- example: First embodiment in text.md
- type: enlarger lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 58.82
- f_number: 6.5
- half_field_deg: 7.25
- magnification: -1/7.78
- wavelength_um: 0.5461
- reading: AI

## Description

A enlarger lens by Fuji Photo Optical Co., Ltd. from the patent "Fixed-focal-length lens system". It
has 7 elements with spherical surfaces only. The focal length is 58.82 mm at f/6.5, with a half
field of 7.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The text says d line. The values are those of the e line (546.1 nm) of known glasses (1.48915 /
  70.2 and 1.49845 / 81.6), so they are used at that wavelength. The Abbe numbers are those of the d
  line.

## System

- Object at a distance of 451.18 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 7.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 71.82 | 2.35 | 1.73692 / 51.2 | element 1 |
| 2 | 26.32 | 6.5 | air |  |
| 3 | -32.581 | 2 | 1.7762 / 49.6 | element 2 |
| 4 | 63.302 | 14 | 1.55156 / 45.4 | element 3 |
| 5 | -35.147 | 20.35 | air |  |
| 6 | 58.561 | 15 | 1.51978 / 52.2 | element 4 |
| 7 | -147.97 | 40.5 | air |  |
| 8 | -60.595 | 1.5 | 1.78927 / 43.7 | element 5 |
| 9 | 48.318 | 6 | 1.49845 / 81.6 | element 6 |
| 10 | -48.318 | 1 | air |  |
| 11 | 75.199 | 5 | 1.48915 / 70.2 | element 7 |
| 12 | -65.348 | 134.2415 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 58.82 | mm | 0.235 | printed | First embodiment in text.md |
| back_infinity | image distance for an object at infinity |  | 126.7 | mm | 0.05 | printed | the table in front of the lens table, "effective back focus Bf" |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification but not the object distance. It is calculated here from the
  table; print and negative are then 700 mm apart in all three embodiments.
- The surfaces are numbered from the side of the print.
- The table was read by an AI from the text of the patent and traced before it was taken.
