# Endoscope objective, 5 elements, f/3.054

- lens: US10007105B2/example-3
- source: US10007105B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 3.054
- half_field_deg: 68.1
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

- Object at a distance of 11.1 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter 0.1757.
- Half field: 68.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.167 | 1.88815 / 40.76 |  |
| 2 | 0.7213 | 0.4616 | air |  |
| 3 | 3.4184 | 0.4541 | 1.97189 / 17.47 |  |
| 4 | 8.6746 | 0.2307 | air |  |
| 5 | infinity | 0.4454 | 1.515 / 75.00 | plane plate |
| 6 | infinity | 0.314 | air |  |
| 7 | infinity | 0.0334 | air | stop |
| 8 | 9.8099 | 0.6679 | 1.73234 / 54.68 |  |
| 9 | -1.6116 | 0.1114 | air |  |
| 10 | 1.5616 | 0.7869 | 1.69979 / 55.53 |  |
| 11 | -0.9511 | 0.2298 | 1.97189 / 17.47 |  |
| 12 | -2.8924 | 0.4302 | air |  |
| 13 | infinity | 0.3341 | 1.51825 / 64.14 | plane plate |
| 14 | infinity | 0.01 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.5568 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray at the printed half field | object on a sphere around the first surface, at the distance given above | 0.5 | mm | 0.015 | printed | IH of Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The entrance pupil is the focal length that follows from the table, 0.5367 mm, divided by the
  printed F-number.
- The patent prints an image height of 0.5 mm.
- The patent prints no focal length. From the table it is 0.5367 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
