# Endoscope objective, 10 elements, 0.9941 mm, f/4.45, two focus positions

- lens: US11903560B2/example-1
- source: US11903560B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.9941
- f_number: 4.45
- half_field_deg: 80.1
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, endoscope
and endoscope system" by OLYMPUS CORPORATION. It has 10 lens elements, 3 pairs of them cemented, and
sees 160.2 degrees at f/4.45. One group moves to go from normal observation to close observation at
a shorter distance; both positions are given. The printed field angle and image height follow from a
real chief ray, which makes it a good test of strong distortion.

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

| position | object distance | d7 | d9 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 20 | 0.3327 | 1.2561 | 4.45 | 80.1 |
| 2 | 2.35 | 1.0978 | 0.4911 | 4.48 | 79.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3067 | 1.88815/40.76 |  |
| 2 | 1.1919 | 0.5784 | air |  |
| 3 | infinity | 0.2629 | 1.523/65.12 | plane-parallel plate |
| 4 | infinity | 0.2717 | air |  |
| 5 | -2.1185 | 0.2805 | 1.88815/40.76 |  |
| 6 | 3.1475 | 0.7733 | 1.85504/23.78 |  |
| 7 | -2.9912 | d7 | air |  |
| 8 | 1.5011 | 0.6092 | 1.48915/70.23 |  |
| 9 | 1.8088 | d9 | air |  |
| 10 | 3.2167 | 0.79 | 1.55098/45.79 |  |
| 11 | -1.2143 | 0.2805 | 1.83945/42.73 |  |
| 12 | -4.6985 | 0.0088 | air |  |
| 13 | infinity | 0.0263 | air | stop |
| 14 | 4.0633 | 0.2805 | 1.59667/35.31 |  |
| 15 | 2.949 | 0.1552 | air |  |
| 16 | infinity | 0.6995 | 1.48915/70.23 |  |
| 17 | -1.4477 | 0.2805 | 1.97189/17.47 |  |
| 18 | -2.0892 | 0.0857 | air |  |
| 19 | 9.0328 | 0.4807 | 1.75844/52.32 |  |
| 20 | -7.0245 | 0.3194 | air |  |
| 21 | infinity | 0.1753 | 1.51825/64.14 | plane-parallel plate |
| 22 | infinity | 0.1516 | 1.51825/64.14 | plane-parallel plate |
| 23 | infinity | 0.1928 | air |  |
| 24 | infinity | 5.1902 | 1.64129/55.38 | plane-parallel plate |
| 25 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 80.1 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 1 in text.md |
| ih_2 | image height of the chief ray, magnitude | 79.8 deg, position 2 | 1 | mm | 0.02 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
