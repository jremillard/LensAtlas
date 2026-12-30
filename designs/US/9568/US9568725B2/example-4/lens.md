# Endoscope objective, 6 elements, 1.091 mm, f/3.054

- lens: US9568725B2/example-4
- source: US9568725B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.091
- f_number: 3.054
- half_field_deg: 66
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.091 mm at f/3.054, with a half field of
66 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 26.0579 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4485 | 1.88815 / 40.76 |  |
| 2 | 1.2941 | 1.011 | air |  |
| 3 | infinity | 0.8909 | 1.515 / 75.00 | plane plate |
| 4 | infinity | 0.2636 | air |  |
| 5 | 1.9246 | 0.6927 | 1.93429 / 18.90 |  |
| 6 | 1.7733 | 0.3211 | air |  |
| 7 | infinity | 0.0668 | air | stop |
| 8 | infinity | 0.293 | air |  |
| 9 | 4.9425 | 1.1191 | 1.82017 / 46.62 |  |
| 10 | -3.2375 | 0.2221 | air |  |
| 11 | 2.8952 | 1.5588 | 1.64129 / 55.38 |  |
| 12 | -1.7817 | 0.5566 | 1.93429 / 18.90 |  |
| 13 | 171.5852 | 0.5563 | air |  |
| 14 | 3.117 | 1.0022 | 1.51825 / 64.14 |  |
| 15 | infinity | 0.0223 | 1.515 / 64.00 | plane plate |
| 16 | infinity | 0.7795 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.091 | mm | 0.00436 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip, cemented to the last lens. The image
  lies on the back of the last glass, so the last thickness is glass and not air.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
