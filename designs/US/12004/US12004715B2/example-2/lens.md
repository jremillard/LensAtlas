# Endoscope objective, 10 elements, 1.174 mm, f/4.92, two focus positions

- lens: US12004715B2/example-2
- source: US12004715B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.174
- f_number: 4.92
- half_field_deg: 60.4
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system and endoscope using the same" by
OLYMPUS CORPORATION. It has 10 lens elements, 3 pairs of them cemented, and sees 120.8 degrees at
f/4.92. Two groups move to go from normal observation to close observation at a shorter distance;
both positions are given. The printed field angle and image height follow from a real chief ray,
which makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | object distance | d10 | d12 | d15 | F-number | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 26.3 | 0.16 | 0.02 | 0.6962 | 4.92 | 60.4 |
| 2 | 3.35 | 0.3448 | 0.2955 | 0.2359 | 5.42 | not given |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.385 | 1.88815/40.76 |  |
| 2 | 1.4871 | 2.377 | air |  |
| 3 | infinity | 0.5 | 1.49557/75.00 | plane-parallel plate |
| 4 | infinity | 0.606 | air |  |
| 5 | -43.4711 | 2 | 1.77621/49.60 |  |
| 6 | -1.9369 | 0.447 | 1.59911/39.24 |  |
| 7 | -10.2589 | 0.02 | air |  |
| 8 | 2.7843 | 0.717 | 1.59667/35.31 |  |
| 9 | -27.1989 | 0.406 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | -4.6572 | 0.24 | 1.51977/52.43 |  |
| 12 | -34.2554 | d12 | air |  |
| 13 | 4.3339 | 0.18 | 1.70442/30.13 |  |
| 14 | 1.4414 | 0.478 | 1.48915/70.23 |  |
| 15 | 2.1269 | d15 | air |  |
| 16 | 2.6219 | 0.638 | 1.77621/49.60 |  |
| 17 | -6.8528 | 0.606 | air |  |
| 18 | -3.6963 | 0.874 | 1.69979/55.53 |  |
| 19 | -1.7059 | 0.478 | 1.93429/18.90 |  |
| 20 | -3.3679 | 0.2 | air |  |
| 21 | infinity | 0.45 | 1.51825/64.14 | plane-parallel plate |
| 22 | infinity | 0.821 | air |  |
| 23 | infinity | 0.55 | 1.88815/40.76 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.174 | mm | 0.0047 | printed | data of Example 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 60.4 deg, position 1 | 1 | mm | 0.02 | printed | data of Example 2 in text.md |
| f_2 | focal length | position 2 | 1.242 | mm | 0.00497 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the distance is printed. The patent does not say from where it counts; it is taken from
  surface 1.
- Field: the patent prints the angle for normal observation only. In position 2 the chief ray that
  meets the image at 1 mm has 50 degrees, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
