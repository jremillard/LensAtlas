# Endoscope objective, 7 elements, 0.615 mm, f/2.98, two focus positions

- lens: US10739577B2/example-2
- source: US10739577B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 0.615
- f_number: 2.98
- half_field_deg: 80.2
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 7 lens elements, one pair of them cemented, and sees 160.4 degrees at f/2.98.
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
| 1 | 14.3 | 0.1628 | 0.6289 | 2.98 | 80.2 |
| 2 | 5.31 | 0.3078 | 0.4839 | 3.07 | 72 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2297 | 1.88815/40.76 |  |
| 2 | 0.8044 | 0.9483 | air |  |
| 3 | infinity | 0.3829 | 1.52300/65.13 | plane-parallel plate |
| 4 | infinity | 0.1471 | air |  |
| 5 | -3.7942 | 1.2817 | 1.48915/70.23 |  |
| 6 | -1.5278 | 0.0296 | air |  |
| 7 | 1.7274 | 0.3787 | 1.65222/33.79 |  |
| 8 | 7.5054 | 0.0191 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 2.1671 | 0.2872 | 1.58482/40.75 |  |
| 11 | 1.0977 | d11 | air |  |
| 12 | 1.9205 | 0.8807 | 1.73234/54.68 |  |
| 13 | -1.2825 | 0.2872 | 1.93429/18.90 |  |
| 14 | infinity | 0.343 | air |  |
| 15 | 3.8561 | 0.6595 | 1.88815/40.76 |  |
| 16 | -3.8561 | 0.284 | air |  |
| 17 | infinity | 0.4786 | 1.51825/64.14 | plane-parallel plate |
| 18 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 19 | infinity | 0.34 | 1.50700/63.26 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 0.615 | mm | 0.00246 | printed | data of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 80.2 deg, position 1 | 0.6 | mm | 0.012 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 0.631 | mm | 0.00252 | printed | data of Example 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 72 deg, position 2 | 0.6 | mm | 0.012 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The values are the distance that is in focus at
  the printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
