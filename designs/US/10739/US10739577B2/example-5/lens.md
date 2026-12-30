# Endoscope objective, 7 elements, 0.61 mm, f/2.97, two focus positions

- lens: US10739577B2/example-5
- source: US10739577B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.61
- f_number: 2.97
- half_field_deg: 80.2
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 7 lens elements, one pair of them cemented, and sees 160.4 degrees at f/2.97.
One group moves to go from normal observation to close observation at a shorter distance; both
positions are given. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d9 | d11 | F-number | half field (deg) |
|---|---|---|---|---|---|
| 1 | 13.6 | 0.1626 | 0.7775 | 2.97 | 80.2 |
| 2 | 4.96 | 0.582 | 0.3582 | 3.1 | 69.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2297 | 1.88815/40.76 |  |
| 2 | 0.8041 | 0.4744 | air |  |
| 3 | infinity | 0.3828 | 1.52300/65.13 | plane-parallel plate |
| 4 | infinity | 0.204 | air |  |
| 5 | -2.2719 | 1.2668 | 1.48915/70.23 |  |
| 6 | -2.4215 | 0.2297 | air |  |
| 7 | 3.4112 | 0.555 | 1.65222/33.79 |  |
| 8 | -3.1575 | 0.0191 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 2.4533 | 0.2871 | 1.51977/52.43 |  |
| 11 | 1.4938 | d11 | air |  |
| 12 | 2.3944 | 0.8614 | 1.77621/49.60 |  |
| 13 | -1.3554 | 0.2871 | 1.93429/18.90 |  |
| 14 | infinity | 0.3254 | air |  |
| 15 | 2.33 | 0.689 | 1.70042/48.52 |  |
| 16 | -9.1628 | 0.4097 | air |  |
| 17 | infinity | 0.4785 | 1.51825/64.14 | plane-parallel plate |
| 18 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 19 | infinity | 0.34 | 1.50700/63.26 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.61 | mm | 0.00244 | printed | data of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 80.2 deg, position 1 | 0.6 | mm | 0.012 | printed | data of Example 5 in text.md |
| f_2 | focal length | position 2 | 0.634 | mm | 0.00254 | printed | data of Example 5 in text.md |
| ih_2 | image height of the chief ray, magnitude | 69.3 deg, position 2 | 0.6 | mm | 0.012 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
