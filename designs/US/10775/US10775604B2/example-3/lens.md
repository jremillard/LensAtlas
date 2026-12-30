# Endoscope objective, 6 elements, 1.028 mm, f/6.178, two focus positions

- lens: US10775604B2/example-3
- source: US10775604B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.028
- f_number: 6.178
- half_field_deg: 69.94
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 6 lens elements, one pair of them cemented, and sees 139.9 degrees at f/6.178.
One group moves to go from normal observation to close observation at a shorter distance; both
positions are given. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d4 | d6 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 16 | 0.16 | 0.7 | 6.178 | 69.94 |
| 2 | 5.68 | 0.49 | 0.37 | 6.212 | 67.28 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.883/40.76 |  |
| 2 | 0.8359 | 0.55 | air |  |
| 3 | -2.339 | 0.42 | 1.883/40.76 |  |
| 4 | -5.702 | d4 | air |  |
| 5 | 1.354 | 0.46 | 1.58913/61.14 |  |
| 6 | 1.581 | d6 | air |  |
| 7 | infinity | 0.03 | air | stop |
| 8 | infinity | 0.15 | air |  |
| 9 | 2.8343 | 1.15 | 1.7725/49.60 |  |
| 10 | -3.2936 | 1.35 | air |  |
| 11 | 2.439 | 1.1 | 1.48749/70.23 |  |
| 12 | -1.322 | 0.52 | 1.95906/17.47 |  |
| 13 | -3.071 | 0.09 | air |  |
| 14 | infinity | 0.8 | 1.521/65.13 | plane-parallel plate |
| 15 | infinity | 0.7435 | air |  |
| 16 | infinity | 0.7 | 1.51633/64.14 | plane-parallel plate |
| 17 | infinity | 0.01 | 1.513/64.00 | cement layer between plates |
| 18 | infinity | 0.5 | 1.61062/50.49 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.028 | mm | 0.00411 | printed | data of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 69.94 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.029 | mm | 0.00412 | printed | data of Example 3 in text.md |
| ih_2 | image height of the chief ray, magnitude | 67.28 deg, position 2 | 1 | mm | 0.02 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
