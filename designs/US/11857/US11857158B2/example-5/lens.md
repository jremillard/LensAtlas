# Endoscope objective, 9 elements, 1 mm, f/3.6

- lens: US11857158B2/example-5
- source: US11857158B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 3.6
- half_field_deg: 80.25
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Optical system, endoscope apparatus and endoscope" by
OLYMPUS CORPORATION. It has 9 lens elements, 3 pairs of them cemented, and sees 160.5 degrees at
f/3.6. The field is very wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 24.2 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 80.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.88815/40.52 |  |
| 2 | 1.7216 | 1.46 | air |  |
| 3 | infinity | 0.57 | 1.523/66.3 | plane-parallel plate |
| 4 | infinity | 0.35 | air |  |
| 5 | -8.5506 | 0.72 | 1.88815/40.52 |  |
| 6 | 2.0726 | 2.01 | 1.85504/23.59 |  |
| 7 | infinity | 0.47 | air |  |
| 8 | 2.0507 | 0.92 | 1.48915/70.04 |  |
| 9 | 2.1645 | 1.67 | air |  |
| 10 | infinity | 0.07 | air | stop |
| 11 | infinity | 0.12 | 2.31649/18.72 | quarter-wave plate, lithium niobate |
| 12 | infinity | 0.18 | 1.51825/63.93 | plane-parallel plate |
| 13 | infinity | 0.03 | air |  |
| 14 | 3.8932 | 1.15 | 1.65222/33.79 |  |
| 15 | -1.6009 | 0.33 | 2.01169/28.27 |  |
| 16 | -8.7901 | 0.03 | air |  |
| 17 | infinity | 0.82 | 1.70442/29.89 |  |
| 18 | -2.9852 | 0.03 | air |  |
| 19 | 14.9972 | 0.96 | 1.48915/70.04 |  |
| 20 | -2.4888 | 0.36 | 1.93429/18.74 |  |
| 21 | -5.2167 | 4.58 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- Field: the image height is not printed. A chief ray at 80.25 degrees meets the image at 0.9906 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
