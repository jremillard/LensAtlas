# Endoscope objective, 5 elements, f/3.015

- lens: US10007105B2/example-1
- source: US10007105B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.015
- half_field_deg: 67.5
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 5
elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 12.5 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 0.179.
- Half field: 67.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.167 | 1.88815 / 40.76 |  |
| 2 | 0.6099 | 0.3197 | air |  |
| 3 | infinity | 0.4454 | 1.515 / 75.00 | plane plate |
| 4 | infinity | 0.0538 | air |  |
| 5 | 0.918 | 0.465 | 1.97189 / 17.47 |  |
| 6 | 0.7442 | 0.2227 | air |  |
| 7 | infinity | 0.0334 | air | stop |
| 8 | 3.1089 | 0.7745 | 1.77621 / 49.60 |  |
| 9 | -1.2282 | 0.1044 | air |  |
| 10 | 1.9026 | 0.8651 | 1.73234 / 54.68 |  |
| 11 | -0.9327 | 0.2487 | 1.97189 / 17.47 |  |
| 12 | -2.4013 | 0.3813 | air |  |
| 13 | infinity | 0.3341 | 1.51825 / 64.14 | plane plate |
| 14 | infinity | 0.01 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.5568 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray at the printed half field | object on a sphere around the first surface, at the distance given above | 0.5 | mm | 0.015 | printed | IH of Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The entrance pupil is the focal length that follows from the table, 0.5396 mm, divided by the
  printed F-number.
- The patent prints an image height of 0.5 mm.
- The patent prints no focal length. From the table it is 0.5396 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
