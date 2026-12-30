# Endoscope objective, 10 elements, 0.9441 mm, f/4.27, two focus positions

- lens: US11903560B2/example-2
- source: US11903560B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.9441
- f_number: 4.27
- half_field_deg: 80.1
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system, image pickup apparatus, endoscope
and endoscope system" by OLYMPUS CORPORATION. It has 10 lens elements, 3 pairs of them cemented, and
sees 160.2 degrees at f/4.27. One group moves to go from normal observation to close observation at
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
| 1 | 12.5 | 0.2743 | 0.8169 | 4.27 | 80.1 |
| 2 | 2.5 | 0.6204 | 0.4708 | 4.27 | 80 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.4934 | 0.3067 | 1.88815/40.7 |  |
| 2 | 1.0334 | 0.6223 | air |  |
| 3 | infinity | 0.2629 | 1.523/65.12 | plane-parallel plate |
| 4 | infinity | 0.2279 | air |  |
| 5 | -2.1616 | 0.2805 | 1.88815/40.76 |  |
| 6 | 1.6293 | 0.7353 | 1.85504/23.78 |  |
| 7 | -4.3089 | d7 | air |  |
| 8 | 1.2585 | 0.6138 | 1.48915/70.23 |  |
| 9 | 1.7264 | d9 | air |  |
| 10 | 2.6012 | 0.75 | 1.55098/45.79 |  |
| 11 | -0.923 | 0.2805 | 1.83945/42.73 |  |
| 12 | -4.488 | 0.0088 | air |  |
| 13 | infinity | 0.0263 | air | stop |
| 14 | 2.4949 | 0.2805 | 1.59667/35.31 |  |
| 15 | 2.1237 | 0.1501 | air |  |
| 16 | 13.2768 | 0.9006 | 1.48915/70.23 |  |
| 17 | -1.3281 | 0.2805 | 1.97189/17.47 |  |
| 18 | -1.9322 | 0.0805 | air |  |
| 19 | 17.3989 | 0.4762 | 1.75844/52.32 |  |
| 20 | -5.1127 | 0.2854 | air |  |
| 21 | infinity | 0.1753 | 1.51825/64.14 | plane-parallel plate |
| 22 | infinity | 0.1516 | 1.51825/64.14 | plane-parallel plate |
| 23 | infinity | 0.1928 | air |  |
| 24 | infinity | 5.1902 | 1.64129/55.38 | plane-parallel plate |
| 25 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih_1 | image height of the chief ray, magnitude | 80.1 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 80 deg, position 2 | 1 | mm | 0.02 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
