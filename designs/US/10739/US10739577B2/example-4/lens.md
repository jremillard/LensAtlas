# Endoscope objective, 7 elements, 0.616 mm, f/3.03, two focus positions

- lens: US10739577B2/example-4
- source: US10739577B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.616
- f_number: 3.03
- half_field_deg: 80.2
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 7 lens elements, one pair of them cemented, and sees 160.4 degrees at f/3.03.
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
| 1 | 13.6 | 0.1626 | 0.6794 | 3.03 | 80.2 |
| 2 | 4.97 | 0.4424 | 0.3997 | 3.17 | 69.1 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2297 | 1.88815/40.76 |  |
| 2 | 0.8041 | 0.5688 | air |  |
| 3 | infinity | 0.3828 | 1.52300/65.13 | plane-parallel plate |
| 4 | infinity | 0.2539 | air |  |
| 5 | -2.8149 | 1.5598 | 1.48915/70.23 |  |
| 6 | -1.5561 | 0.0296 | air |  |
| 7 | 2.5499 | 0.8444 | 1.65222/33.79 |  |
| 8 | infinity | 0.0191 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 3.1315 | 0.2871 | 1.51977/52.43 |  |
| 11 | 1.4515 | d11 | air |  |
| 12 | 2.2357 | 0.8614 | 1.77621/49.60 |  |
| 13 | -1.4888 | 0.2871 | 1.93429/18.90 |  |
| 14 | infinity | 0.3254 | air |  |
| 15 | 2.2538 | 0.689 | 1.70042/48.52 |  |
| 16 | -9.1628 | 0.3553 | air |  |
| 17 | infinity | 0.4785 | 1.51825/64.14 | plane-parallel plate |
| 18 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 19 | infinity | 0.34 | 1.50700/63.26 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.616 | mm | 0.00246 | printed | data of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 80.2 deg, position 1 | 0.6 | mm | 0.012 | printed | data of Example 4 in text.md |
| f_2 | focal length | position 2 | 0.641 | mm | 0.00256 | printed | data of Example 4 in text.md |
| ih_2 | image height of the chief ray, magnitude | 69.1 deg, position 2 | 0.6 | mm | 0.012 | printed | data of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
