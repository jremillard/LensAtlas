# Endoscope objective, 2 elements, 0.334 mm, f/4.186

- lens: US10809523B2/example-1
- source: US10809523B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.334
- f_number: 4.186
- half_field_deg: 45.3
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 2 lens elements, and sees 90.6 degrees at f/4.186. The field is very wide, with strong barrel
distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.77066/71.79 |  |
| 2 | 0.3 | 0.1 | air |  |
| 3 | infinity | 0.03 | air |  |
| 4 | infinity | 0.45 | 1.52300/65.13 | plane-parallel plate |
| 5 | infinity | 0.01 | air | stop |
| 6 | infinity | 0.41 | 1.88815/40.76 |  |
| 7 | -0.427 | 0.474 | air |  |
| 8 | infinity | 0.3 | 1.51825/64.14 | plane-parallel plate |
| 9 | infinity | 0.02 | 1.50688/64.00 | cement layer between plates |
| 10 | infinity | 0.3 | 1.61350/50.49 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.334 | mm | 0.00134 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Image: the paraxial focus for an object at infinity lies 0.035 mm behind the printed image plane,
  in the other examples before it. The printed total length 2.29 and the focal length fit the table,
  so it is kept.
- Object: the patent does not print its distance. With the printed spaces the image plane is the
  focus of an object that is far away, so infinity is used.
- Field: the image height is not printed. A chief ray at 45.3 degrees meets the image at 0.2419 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
