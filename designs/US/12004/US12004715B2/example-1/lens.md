# Endoscope objective, 10 elements, 0.907 mm, f/2.95, two focus positions

- lens: US12004715B2/example-1
- source: US12004715B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.907
- f_number: 2.95
- half_field_deg: 79
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 10 lens elements, 2 pairs of them cemented, and sees 158 degrees at
f/2.95. Two groups move to go from normal observation to close observation at a shorter distance;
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

| position | object distance | d9 | d11 | d14 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 15 | 0.2504 | 0.0265 | 1.8762 | 2.95 | 79 |
| 2 | 2.66 | 0.711 | 0.2767 | 1.1654 | 3 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815/40.76 |  |
| 2 | 1.2815 | 1.335 | air |  |
| 3 | -2.7347 | 0.797 | 1.51825/64.14 |  |
| 4 | -1.6935 | 0.231 | air |  |
| 5 | -2.1424 | 0.542 | 1.72733/29.23 |  |
| 6 | 15.3785 | 0.695 | 1.77621/49.60 |  |
| 7 | -2.5873 | 0.02 | air |  |
| 8 | 2.9604 | 0.718 | 1.59667/35.31 |  |
| 9 | -14.246 | d9 | air |  |
| 10 | -4.4554 | 0.286 | 1.75453/35.33 |  |
| 11 | -13.9667 | d11 | air |  |
| 12 | infinity | 0.02 | air | stop |
| 13 | 2.2922 | 0.285 | 1.73429/28.46 |  |
| 14 | 1.5748 | d14 | air |  |
| 15 | 8.8855 | 0.76 | 1.77621/49.60 |  |
| 16 | -2.818 | 0.032 | air |  |
| 17 | 5.0609 | 1.054 | 1.69979/55.53 |  |
| 18 | -1.8002 | 0.478 | 1.97189/17.47 |  |
| 19 | -26.0438 | 0.152 | air |  |
| 20 | infinity | 0.32 | 1.51825/64.14 | plane-parallel plate |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.88 | 1.51825/64.14 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.907 | mm | 0.00363 | printed | data of Example 1 in text.md |
| ih_1 | image height of the chief ray, magnitude | 79 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.02 | mm | 0.00408 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: at 79 degrees the chief ray meets the image at 1.005 mm in position 1; the patent prints 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 57.8 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
