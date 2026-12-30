# Endoscope objective, 9 elements, 1.07 mm, f/3.57, two focus positions

- lens: US11815739B2/example-1
- source: US11815739B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.07
- f_number: 3.57
- half_field_deg: 70.905
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope optical system, endoscope, image pickup unit and
endoscope insertion device" by OLYMPUS CORPORATION. It has 9 lens elements, 4 pairs of them
cemented, and sees 141.8 degrees at f/3.57. One group moves to go from normal observation to
magnified observation at a shorter distance; both positions are given. The field is very wide, with
strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d9 | d17 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 13.3 | 0.47 | 1.87 | 4.89 | 3.57 | 70.905 |
| 2 | 4.7 | 1.26 | 1.08 | 4.89 | 3.53 | 69.31 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.53 | 1.88300/40.76 |  |
| 2 | 1.883 | 1.99 | air |  |
| 3 | infinity | 0.61 | 1.49400/75.01 | plane-parallel plate |
| 4 | infinity | 0.5 | air |  |
| 5 | -13.349 | 0.53 | 1.88300/40.76 |  |
| 6 | 2.161 | 3.13 | 1.84666/23.78 |  |
| 7 | 997.256 | d7 | air |  |
| 8 | 2.083 | 0.82 | 1.48749/70.23 |  |
| 9 | 2.19 | d9 | air |  |
| 10 | infinity | 0.09 | air | stop |
| 11 | 4.05 | 1.14 | 1.63854/55.38 |  |
| 12 | -1.705 | 0.46 | 1.88300/40.76 |  |
| 13 | infinity | 0.71 | 1.69895/30.13 |  |
| 14 | -3.657 | 0.05 | air |  |
| 15 | 7.396 | 1.08 | 1.48749/70.23 |  |
| 16 | -3.572 | 0.53 | 1.95906/17.47 |  |
| 17 | -6.112 | d17 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.07 | mm | 0.00428 | printed | data of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.06 | mm | 0.00424 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- Field: the image height is not printed. A chief ray at 70.905 degrees meets the image at 1.001 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
