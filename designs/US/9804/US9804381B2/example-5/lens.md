# Oblique-viewing endoscope objective, 4 elements, 0.617 mm, f/5.588

- lens: US9804381B2/example-5
- source: US9804381B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.617
- f_number: 5.588
- half_field_deg: 50.2
- wavelength_um: 0.5461
- reading: AI

## Description

An oblique-viewing endoscope objective by Olympus from the patent "Endoscope objective optical
system". It has 4 elements with spherical surfaces only. The focal length is 0.617 mm at f/5.588,
with a half field of 50.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 5.4264 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2955 | 1.88815 / 40.76 |  |
| 2 | 0.962 | 0.3246 | air |  |
| 3 | infinity | 3.3794 | 1.88815 / 40.76 | plane plate |
| 4 | infinity | 0.2229 | air |  |
| 5 | infinity | 0.0775 | air | stop |
| 6 | 1.7223 | 0.4823 | 1.73234 / 54.68 |  |
| 7 | -3.3188 | 0.1367 | air |  |
| 8 | infinity | 0.2907 | 1.523 / 65.13 | plane plate |
| 9 | infinity | 0.2422 | air |  |
| 10 | 1.4769 | 0.763 | 1.5343 / 48.84 |  |
| 11 | -0.8247 | 0.2907 | 1.93429 / 18.90 |  |
| 12 | -3.8931 | 0.3604 | air |  |
| 13 | infinity | 0.3198 | 1.51825 / 64.14 | plane plate |
| 14 | infinity | 0.0097 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.3876 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.617 | mm | 0.00247 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The thick block behind the first lens is a prism that turns the direction of view. Its light path
  is drawn straight, as in the table.
- The patent says "nd" in the head of the tables; its text says that these are indices for the e
  line.
- The patent prints an image height of 0.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
