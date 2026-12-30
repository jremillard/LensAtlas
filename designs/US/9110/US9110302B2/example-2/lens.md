# Endoscope objective, 9 elements, 1.14 mm, f/6.09

- lens: US9110302B2/example-2
- source: US9110302B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.14
- f_number: 6.09
- half_field_deg: 79.925
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope optical system". It has 9 elements with
spherical surfaces only. The focal length is 1.14 mm at f/6.09, with a half field of 79.925 degrees.
The second group moves for close observation with a higher magnification.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 12.9 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 79.925 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.883 / 40.76 |  |
| 2 | 1.143 | 0.8 | air |  |
| 3 | infinity | 0.4 | 1.521 / 65.12 | plane plate |
| 4 | infinity | 0.2 | air |  |
| 5 | -3.168 | 1.7 | 1.58144 / 40.75 |  |
| 6 | -2.275 | 0.3 | air |  |
| 7 | 5.612 | 0.8 | 1.51742 / 52.43 |  |
| 8 | -1.347 | 0.3 | 1.92286 / 18.90 |  |
| 9 | -2.088 | 0.1 | air |  |
| 10 | infinity | 0.03 | air | stop |
| 11 | infinity | 0.26 | air |  |
| 12 | infinity | 0.3 | 1.7725 / 49.60 |  |
| 13 | 1.355 | 0.55 | 1.72825 / 28.46 |  |
| 14 | 3.429 | 0.1 | air |  |
| 15 | infinity | 1.7 | air |  |
| 16 | 4.388 | 1.2 | 1.816 / 46.62 |  |
| 17 | -5.888 | 0.01 | air |  |
| 18 | 4.441 | 1.53 | 1.603 / 65.44 |  |
| 19 | -2.32 | 0.3 | 1.92286 / 18.90 |  |
| 20 | 11.964 | 0.13 | air |  |
| 21 | infinity | 0.4 | 1.523 / 58.59 | plane plate |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.75 | 1.51633 / 64.14 | plane plate |
| 24 | infinity | 0.01 | 1.513 / 64.01 | plane plate |
| 25 | infinity | 0.65 | 1.5051 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.14 | mm | 0.00456 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the object. The object distances here are calculated
  from the table: with them the picture falls on the printed image plane. In parallel light the
  focus lies in front of that plane.
- The spaces on both sides of the moving second group are printed for normal observation only. For
  high magnification the patent gives a focal length of 1.40 mm at F/7.49 and a full angle of 90.00
  degrees.
- The table was read by an AI from the text of the patent and traced before it was taken.
