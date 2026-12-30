# Endoscope objective, 10 elements, 1.124 mm, f/3.48, two focus positions

- lens: US12004715B2/example-7
- source: US12004715B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.124
- f_number: 3.48
- half_field_deg: 65.4
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 10 lens elements, 3 pairs of them cemented, and sees 130.8 degrees at
f/3.48. Two groups move to go from normal observation to close observation at a shorter distance;
both positions are given. The printed field angle and image height follow from a real chief ray,
which makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d12 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 0.15 | 0.3002 | 0.7108 | 3.48 | 65.4 |
| 2 | 2.48 | 0.6298 | 0.2621 | 0.2691 | 3.56 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.88815/40.76 |  |
| 2 | 1.3136 | 1.173 | air |  |
| 3 | infinity | 0.45 | 1.51825/64.14 | plane-parallel plate |
| 4 | infinity | 1.04 | air |  |
| 5 | -22.0438 | 1.6 | 1.77621/49.60 |  |
| 6 | -1.9707 | 0.32 | 1.58482/40.75 |  |
| 7 | -5.4934 | 0.02 | air |  |
| 8 | 3.1357 | 0.717 | 1.59667/35.31 |  |
| 9 | -11.8675 | d9 | air |  |
| 10 | -29.3373 | 0.4 | 1.85504/23.78 |  |
| 11 | 5.4879 | 0.1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 146.8933 | 0.3 | 1.67340/47.23 |  |
| 14 | 1.2019 | 0.65 | 1.53947/74.70 |  |
| 15 | 27.7287 | d15 | air |  |
| 16 | 3.1252 | 1.2 | 1.77621/49.60 |  |
| 17 | -11.8652 | 0.241 | air |  |
| 18 | 11.7363 | 1.5 | 1.53947/74.70 |  |
| 19 | -2.0431 | 0.35 | 1.97189/17.47 |  |
| 20 | -4.0454 | 0.124 | air |  |
| 21 | infinity | 0.35 | 1.51825/64.14 | plane-parallel plate |
| 22 | infinity | 0.934 | air |  |
| 23 | infinity | 0.8 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.124 | mm | 0.0045 | printed | data of Example 7 in text.md |
| ih_1 | image height of the chief ray, magnitude | 65.4 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 7 in text.md |
| f_2 | focal length | position 2 | 1.248 | mm | 0.00499 | printed | data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 49.9 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
