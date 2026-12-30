# Endoscope objective, 10 elements, 0.937 mm, f/3.15, two focus positions

- lens: US12004715B2/example-4
- source: US12004715B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.937
- f_number: 3.15
- half_field_deg: 77.65
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 10 lens elements, 2 pairs of them cemented, and sees 155.3 degrees at
f/3.15. Two groups move to go from normal observation to close observation at a shorter distance;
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
| 1 | 15 | 0.2036 | 0.02 | 1.7759 | 3.15 | 77.65 |
| 2 | 3.66 | 0.3402 | 0.526 | 1.1333 | 3.16 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815/40.76 |  |
| 2 | 1.2649 | 1.323 | air |  |
| 3 | -3.4997 | 0.797 | 1.51825/64.14 |  |
| 4 | -1.6811 | 0.126 | air |  |
| 5 | -1.9395 | 0.542 | 1.72733/29.23 |  |
| 6 | 19.3591 | 1.036 | 1.77621/49.60 |  |
| 7 | -2.5749 | 0.02 | air |  |
| 8 | 2.6839 | 0.718 | 1.59667/35.31 |  |
| 9 | -10.7355 | d9 | air |  |
| 10 | -3.7069 | 0.286 | 1.75453/35.33 |  |
| 11 | -9.7789 | d11 | air |  |
| 12 | infinity | 0.02 | air | stop |
| 13 | 2.9773 | 0.285 | 1.73429/28.46 |  |
| 14 | 1.7166 | d14 | air |  |
| 15 | 5.7655 | 0.76 | 1.77621/49.60 |  |
| 16 | -3.1662 | 0.032 | air |  |
| 17 | 6.5961 | 1.054 | 1.69979/55.53 |  |
| 18 | -1.7956 | 0.478 | 1.97189/17.47 |  |
| 19 | -35.2137 | 0.157 | air |  |
| 20 | infinity | 0.32 | 1.51825/64.14 | plane-parallel plate |
| 21 | infinity | 0.5 | air |  |
| 22 | infinity | 0.88 | 1.51825/64.14 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.937 | mm | 0.00375 | printed | data of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 77.65 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 4 in text.md |
| f_2 | focal length | position 2 | 1.024 | mm | 0.0041 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 59.6 degrees, calculated.
- Object: at the printed 3.66 mm the image of position 2 is not at the image plane; it is there for
  2.76 mm. Example 1 has 2.66, so this may be a misprint. The printed number is kept.
- The table was read by an AI from the text of the patent and traced before it was taken.
