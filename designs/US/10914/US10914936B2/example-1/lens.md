# Endoscope objective, 9 elements, 1 mm, f/3.58, two focus positions

- lens: US10914936B2/example-1
- source: US10914936B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.0
- f_number: 3.58
- half_field_deg: 72.45
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Endoscope and image pickup apparatus" by OLYMPUS
CORPORATION. It has 9 lens elements, 3 pairs of them cemented, and sees 144.9 degrees at f/3.58. One
group moves to go from normal observation to close observation at a shorter distance; both positions
are given. The field is very wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d7 | d9 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 24 | 0.47 | 1.43 | 3.58 | 72.45 |
| 2 | 6.94 | 1.2 | 0.7 | 3.53 | 69.7 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.49 | 1.88815/40.52 |  |
| 2 | 1.812 | 0.79 | air |  |
| 3 | infinity | 0.84 | 1.52300/66.3 | plane-parallel plate |
| 4 | infinity | 0.34 | air |  |
| 5 | -4.881 | 0.56 | 1.88815/40.52 |  |
| 6 | 1.866 | 2.13 | 1.85504/23.59 |  |
| 7 | 77.332 | d7 | air |  |
| 8 | 2.01 | 0.81 | 1.48915/70.04 |  |
| 9 | 2.149 | d9 | air |  |
| 10 | 3.354 | 1.13 | 1.65222/33.53 |  |
| 11 | -1.665 | 0.32 | 2.01169/28.07 |  |
| 12 | -9.987 | 0.04 | air |  |
| 13 | infinity | 0.56 | air | stop |
| 14 | 512.363 | 0.95 | 1.70442/29.89 |  |
| 15 | -3.552 | 0.36 | air |  |
| 16 | 9.128 | 0.94 | 1.48915/70.04 |  |
| 17 | -2.18 | 0.39 | 1.93429/18.74 |  |
| 18 | -4.093 | 4.59 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | data of Example 1 in text.md |
| f_2 | focal length | position 2 | 1.01 | mm | 0.00404 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- Field: the image height is not printed. A chief ray at 72.45 degrees meets the image at 0.9838 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
