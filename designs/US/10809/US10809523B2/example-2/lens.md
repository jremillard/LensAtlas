# Endoscope objective, 3 elements, 0.31 mm, f/4.079

- lens: US10809523B2/example-2
- source: US10809523B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.31
- f_number: 4.079
- half_field_deg: 48.45
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 3 lens elements, and sees 96.9 degrees at f/4.079. The field is very wide, with strong barrel
distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at a distance of 6.5 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.77066/71.79 |  |
| 2 | 0.3 | 0.09 | air |  |
| 3 | infinity | 0.03 | air |  |
| 4 | infinity | 0.45 | 1.52300/65.13 | plane-parallel plate |
| 5 | infinity | 0.01 | air | stop |
| 6 | infinity | 0.39 | 1.88815/40.76 |  |
| 7 | -0.459 | 0.52 | air |  |
| 8 | 0.951 | 0.34 | 1.51825/64.14 |  |
| 9 | infinity | 0.02 | 1.50688/64.00 | cement layer between plates |
| 10 | infinity | 0.3 | 1.61350/50.49 | plane-parallel plate |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.31 | mm | 0.00124 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- Field: the image height is not printed. A chief ray at 48.45 degrees meets the image at 0.2419 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
