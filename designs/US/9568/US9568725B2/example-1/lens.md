# Endoscope objective, 6 elements, 1.047 mm, f/2.979

- lens: US9568725B2/example-1
- source: US9568725B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.047
- f_number: 2.979
- half_field_deg: 66.7
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.047 mm at f/2.979, with a half field of
66.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 26.7261 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4454 | 1.88815 / 40.76 |  |
| 2 | 1.3675 | 1.069 | air |  |
| 3 | -10.2962 | 1.0022 | 1.93429 / 18.90 |  |
| 4 | -5.6258 | 0.3341 | air |  |
| 5 | infinity | 0.8909 | 1.49557 / 75.00 | plane plate |
| 6 | infinity | 0.0668 | air | stop |
| 7 | infinity | 0.4009 | air |  |
| 8 | 9.4766 | 1.559 | 1.88815 / 40.76 |  |
| 9 | -3.5835 | 0.2227 | air |  |
| 10 | 3.9243 | 1.559 | 1.69979 / 55.53 |  |
| 11 | -1.9065 | 0.6682 | 1.93429 / 18.90 |  |
| 12 | infinity | 0.5791 | air |  |
| 13 | 3.5835 | 1.0022 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0223 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.7795 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.047 | mm | 0.00419 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip, cemented to the last lens. The image
  lies on the back of the last glass, so the last thickness is glass and not air.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
