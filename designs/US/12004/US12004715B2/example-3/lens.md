# Endoscope objective, 9 elements, 1.064 mm, f/3.92, two focus positions

- lens: US12004715B2/example-3
- source: US12004715B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.064
- f_number: 3.92
- half_field_deg: 76.7
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 9 lens elements, 2 pairs of them cemented, and sees 153.4 degrees at
f/3.92. Two groups move to go from normal observation to close observation at a shorter distance;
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

| position | object distance | d9 | d12 | d14 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 0.115 | 0.0333 | 1.5 | 3.92 | 76.7 |
| 2 | 2.22 | 0.502 | 0.7842 | 0.3621 | 4.69 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.38 | 1.88815/40.76 |  |
| 2 | 1.1477 | 1.498 | air |  |
| 3 | infinity | 0.5 | 1.51825/64.14 | plane-parallel plate |
| 4 | infinity | 0.606 | air |  |
| 5 | -6.4863 | 2 | 1.77621/49.60 |  |
| 6 | -1.5836 | 0.45 | 1.59911/39.24 |  |
| 7 | -4.0682 | 0.02 | air |  |
| 8 | 5.5995 | 0.717 | 1.59667/35.31 |  |
| 9 | -7.9918 | d9 | air |  |
| 10 | -6.4172 | 0.24 | 1.51977/52.43 |  |
| 11 | -34.2554 | 0.02 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 11.9362 | 0.3 | 1.59667/35.31 |  |
| 14 | 2.3063 | d14 | air |  |
| 15 | 4.2276 | 0.638 | 1.77621/49.60 |  |
| 16 | 11.0452 | 0.215 | air |  |
| 17 | 3.4879 | 1.85 | 1.48915/70.23 |  |
| 18 | -1.7623 | 0.478 | 1.93429/18.90 |  |
| 19 | -3.0209 | 0.391 | air |  |
| 20 | infinity | 0.5 | 1.51825/64.14 | plane-parallel plate |
| 21 | infinity | 2.229 | air |  |
| 22 | infinity | 0.8 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.064 | mm | 0.00426 | printed | data of Example 3 in text.md |
| ih_1 | image height of the chief ray, magnitude | 76.7 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 3 in text.md |
| f_2 | focal length | position 2 | 1.309 | mm | 0.00524 | printed | data of Example 3 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 46.6 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
