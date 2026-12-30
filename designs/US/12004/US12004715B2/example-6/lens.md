# Endoscope objective, 11 elements, 1.084 mm, f/3.42, two focus positions

- lens: US12004715B2/example-6
- source: US12004715B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.084
- f_number: 3.42
- half_field_deg: 65
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 11 lens elements, 3 pairs of them cemented, and sees 130 degrees at
f/3.42. Two groups move to go from normal observation to close observation at a shorter distance;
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
| 1 | 26.3 | 0.15 | 0.3435 | 0.5685 | 3.42 | 65 |
| 2 | 3 | 0.57 | 0.256 | 0.236 | 3.48 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.34 | 1.88815/40.76 |  |
| 2 | 1.3383 | 1.078 | air |  |
| 3 | 6.044 | 0.45 | 1.48915/70.23 |  |
| 4 | 2.0791 | 0.843 | air |  |
| 5 | 14.182 | 1.6 | 1.77621/49.60 |  |
| 6 | -1.6879 | 0.32 | 1.58482/40.75 |  |
| 7 | -4.5957 | 0.02 | air |  |
| 8 | 4.0754 | 0.717 | 1.59667/35.31 |  |
| 9 | -8.6881 | d9 | air |  |
| 10 | -19.9927 | 0.4 | 1.85504/23.78 |  |
| 11 | 6.0323 | 0.2 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 7.0194 | 0.3 | 1.64268/44.87 |  |
| 14 | 1.2018 | 0.65 | 1.49846/81.54 |  |
| 15 | 4.6383 | d15 | air |  |
| 16 | 3.0725 | 0.8 | 1.77621/49.60 |  |
| 17 | -6.843 | 0.241 | air |  |
| 18 | 10.9631 | 1.5 | 1.53947/74.70 |  |
| 19 | -2.0587 | 0.35 | 1.97189/17.47 |  |
| 20 | -5.006 | 0.116 | air |  |
| 21 | infinity | 0.5 | 1.51825/64.14 | plane-parallel plate |
| 22 | infinity | 0.8 | air |  |
| 23 | infinity | 0.55 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.084 | mm | 0.00434 | printed | data of Example 6 in text.md |
| ih_1 | image height of the chief ray, magnitude | 65 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 6 in text.md |
| f_2 | focal length | position 2 | 1.176 | mm | 0.0047 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 51.7 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
