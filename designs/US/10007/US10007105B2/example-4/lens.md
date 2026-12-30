# Endoscope objective, 5 elements, f/3.051

- lens: US10007105B2/example-4
- source: US10007105B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.051
- half_field_deg: 81.4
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

- Object at a distance of 9.93 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 0.1663.
- Half field: 81.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.167 | 1.88815 / 40.76 |  |
| 2 | 0.6351 | 0.4002 | air |  |
| 3 | infinity | 0.4454 | 1.515 / 75.00 | plane plate |
| 4 | infinity | 0.1518 | air |  |
| 5 | 1.0084 | 0.4561 | 1.93429 / 18.90 |  |
| 6 | 0.8149 | 0.3361 | air |  |
| 7 | infinity | 0.0334 | air | stop |
| 8 | 2.5467 | 0.7796 | 1.82017 / 46.62 |  |
| 9 | -1.5164 | 0.1172 | air |  |
| 10 | 1.4843 | 0.8253 | 1.65425 / 58.55 |  |
| 11 | -0.8704 | 0.2371 | 1.93429 / 18.90 |  |
| 12 | -3.2278 | 0.3005 | air |  |
| 13 | infinity | 0.3341 | 1.51825 / 64.14 | plane plate |
| 14 | infinity | 0.01 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.5568 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray at the printed half field | object on a sphere around the first surface, at the distance given above | 0.5 | mm | 0.015 | printed | IH of Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The entrance pupil is the focal length that follows from the table, 0.5073 mm, divided by the
  printed F-number.
- The patent prints an image height of 0.5 mm.
- The patent prints no focal length. From the table it is 0.5073 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
