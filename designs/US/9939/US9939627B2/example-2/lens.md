# Endoscope objective, 4 elements, 1.03029 mm, f/5.161

- lens: US9939627B2/example-2
- source: US9939627B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.03029
- f_number: 5.161
- half_field_deg: 68.9
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Objective optical system for endoscope". It has 4
elements with spherical surfaces only. The focal length is 1.03029 mm at f/5.161, with a half field
of 68.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 15.6 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 68.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3072 | 1.88815 / 40.76 |  |
| 2 | 0.7379 | 0.5222 | air |  |
| 3 | 3.2645 | 1.6897 | 1.83945 / 42.73 |  |
| 4 | -1.7569 | 0.0461 | air |  |
| 5 | infinity | 0.0461 | air | stop |
| 6 | infinity | 1.2289 | 1.523 / 65.13 | plane plate |
| 7 | infinity | 0.0768 | air |  |
| 8 | 3.0274 | 1.106 | 1.75844 / 52.32 |  |
| 9 | -1.4905 | 0.4608 | 1.97189 / 17.47 |  |
| 10 | -3.8354 | 0.4565 | air |  |
| 11 | infinity | 0.768 | 1.51825 / 64.14 | plane plate |
| 12 | infinity | 0.0154 | 1.515 / 64.00 | plane plate |
| 13 | infinity | 0.768 | 1.6135 / 50.49 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.03029 | mm | 0.00412 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip. The image lies on the back of the last
  glass, so the last thickness is glass and not air.
- The patent does not print the distance of the object. It is calculated from the table, so that the
  picture falls on the image plane; in parallel light the focus lies in front of that plane.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
