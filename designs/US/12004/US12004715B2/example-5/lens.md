# Endoscope objective, 11 elements, 1.089 mm, f/3.56, two focus positions

- lens: US12004715B2/example-5
- source: US12004715B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.089
- f_number: 3.56
- half_field_deg: 67.5
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 11 lens elements, 4 pairs of them cemented, and sees 135 degrees at
f/3.56. Two groups move to go from normal observation to close observation at a shorter distance;
both positions are given. The printed field angle and image height follow from a real chief ray,
which makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d13 | d16 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 0.15 | 0.0212 | 0.9745 | 3.56 | 67.5 |
| 2 | 3.65 | 0.3633 | 0.618 | 0.1644 | 3.81 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.383 | 1.88815/40.76 |  |
| 2 | 1.226 | 1.379 | air |  |
| 3 | infinity | 0.35 | 1.88815/40.76 | plane-parallel plate |
| 4 | infinity | 0.48 | air |  |
| 5 | -8.7232 | 1.6 | 1.77621/49.60 |  |
| 6 | -2.5072 | 0.32 | 1.58482/40.75 |  |
| 7 | -3.527 | 0.02 | air |  |
| 8 | 5.4575 | 0.717 | 1.59667/35.31 |  |
| 9 | -4.8801 | d9 | air |  |
| 10 | -5.2079 | 0.3 | 1.51825/64.14 |  |
| 11 | -4.7433 | 0.24 | 1.51977/52.43 |  |
| 12 | -34.2554 | 0.1 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 8.7235 | 0.3 | 1.59667/35.31 |  |
| 15 | 1.1844 | 0.65 | 1.49846/81.54 |  |
| 16 | 4.1376 | d16 | air |  |
| 17 | 2.9597 | 0.638 | 1.77621/49.60 |  |
| 18 | -7.5247 | 0.239 | air |  |
| 19 | 10.464 | 1 | 1.48915/70.23 |  |
| 20 | -2.5938 | 0.35 | 1.93429/18.90 |  |
| 21 | -21.5658 | 0.15 | air |  |
| 22 | infinity | 0.55 | 1.51825/64.14 | plane-parallel plate |
| 23 | infinity | 0.596 | air |  |
| 24 | infinity | 0.8 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.089 | mm | 0.00436 | printed | data of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 67.5 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 5 in text.md |
| f_2 | focal length | position 2 | 1.157 | mm | 0.00463 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 53.3 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
