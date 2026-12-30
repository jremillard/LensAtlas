# Endoscope objective, 9 elements, 1 mm, f/3.6

- lens: US11857158B2/example-2
- source: US11857158B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- f_number: 3.6
- half_field_deg: 76.3
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Optical system, endoscope apparatus and endoscope" by
OLYMPUS CORPORATION. It has 9 lens elements, 3 pairs of them cemented, and sees 152.6 degrees at
f/3.6. The field is very wide, with strong barrel distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at a distance of 22.6 from surface 1.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.49 | 1.88815/40.52 |  |
| 2 | 1.6876 | 1.42 | air |  |
| 3 | infinity | 0.56 | 1.523/66.3 | plane-parallel plate |
| 4 | infinity | 0.34 | air |  |
| 5 | -8.2416 | 0.7 | 1.88815/40.52 |  |
| 6 | 1.999 | 2.02 | 1.85504/23.59 |  |
| 7 | infinity | 0.46 | air |  |
| 8 | 1.999 | 0.88 | 1.48915/70.04 |  |
| 9 | 2.107 | 1.63 | air |  |
| 10 | infinity | 0.07 | air | stop |
| 11 | 3.9026 | 1.09 | 1.65222/33.79 |  |
| 12 | -1.588 | 0.42 | 2.01169/28.27 |  |
| 13 | -7.6482 | 0.04 | air |  |
| 14 | infinity | 0.15 | 2.31649/18.72 | quarter-wave plate, lithium niobate |
| 15 | infinity | 0.15 | 1.51825/63.93 | plane-parallel plate |
| 16 | infinity | 0.03 | air |  |
| 17 | infinity | 0.7 | 1.70442/29.89 |  |
| 18 | -2.9908 | 0.03 | air |  |
| 19 | 17.82 | 0.94 | 1.48915/70.04 |  |
| 20 | -2.3806 | 0.42 | 1.93429/18.74 |  |
| 21 | -5.0866 | 4.56 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- Field: the image height is not printed. A chief ray at 76.3 degrees meets the image at 0.9796 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
