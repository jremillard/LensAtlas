# Endoscope objective, 10 elements, 1.109 mm, f/3.02, two focus positions

- lens: US12004715B2/example-8
- source: US12004715B2
- example: Example 8, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.109
- f_number: 3.02
- half_field_deg: 66.95
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 10 lens elements, 3 pairs of them cemented, and sees 133.9 degrees at
f/3.02. Two groups move to go from normal observation to close observation at a shorter distance;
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
| 1 | 26.3 | 0.15 | 0.2444 | 0.6918 | 3.02 | 66.95 |
| 2 | 2.18 | 0.7358 | 0.1052 | 0.2452 | 3.03 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.88815/40.76 |  |
| 2 | 1.2866 | 1.2 | air |  |
| 3 | infinity | 0.45 | 1.51825/64.14 | plane-parallel plate |
| 4 | infinity | 0.93 | air |  |
| 5 | -9.2138 | 1.6 | 1.77621/49.60 |  |
| 6 | -2.1791 | 0.32 | 1.79192/25.68 |  |
| 7 | -3.264 | 0.02 | air |  |
| 8 | 3.0261 | 0.717 | 1.65222/33.79 |  |
| 9 | 201.4069 | d9 | air |  |
| 10 | 2.9154 | 0.4 | 1.93429/18.90 |  |
| 11 | 1.7853 | 0.2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -8.415 | 0.3 | 1.67340/47.23 |  |
| 14 | 1.4007 | 0.65 | 1.53947/74.70 |  |
| 15 | -12.4275 | d15 | air |  |
| 16 | 2.9859 | 1.2 | 1.77621/49.60 |  |
| 17 | -14.1885 | 0.24 | air |  |
| 18 | 12.778 | 1.5 | 1.53947/74.70 |  |
| 19 | -1.9349 | 0.35 | 1.97189/17.47 |  |
| 20 | -3.888 | 1.12 | air |  |
| 21 | infinity | 0.7 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.109 | mm | 0.00444 | printed | data of Example 8 in text.md |
| ih_1 | image height of the chief ray, magnitude | 66.95 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 8 in text.md |
| f_2 | focal length | position 2 | 1.219 | mm | 0.00488 | printed | data of Example 8 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 50.8 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
