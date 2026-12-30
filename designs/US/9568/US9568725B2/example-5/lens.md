# Endoscope objective, 6 elements, 0.967 mm, f/2.987

- lens: US9568725B2/example-5
- source: US9568725B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.967
- f_number: 2.987
- half_field_deg: 81.4
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope objective optical system". It has 6
elements with spherical surfaces only. The focal length is 0.967 mm at f/2.987, with a half field of
81.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 21.6783 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 81.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5828 | 1.88815 / 40.76 |  |
| 2 | 1.38 | 1.2587 | air |  |
| 3 | -3.9557 | 1.8182 | 1.85504 / 23.78 |  |
| 4 | -3.6853 | 0.4429 | air |  |
| 5 | infinity | 0.9324 | 1.49357 / 75.00 | plane plate |
| 6 | infinity | 0.4196 | air |  |
| 7 | infinity | 0.0699 | air | stop |
| 8 | infinity | 0.2331 | air |  |
| 9 | 8.3963 | 1.7716 | 1.83932 / 37.16 |  |
| 10 | -5.4522 | 0.2564 | air |  |
| 11 | 5.2308 | 1.8182 | 1.73234 / 54.68 |  |
| 12 | -1.958 | 0.7459 | 1.93429 / 18.90 |  |
| 13 | -22.1492 | 0.8858 | air |  |
| 14 | 3.4615 | 1.1655 | 1.51825 / 64.14 |  |
| 15 | infinity | 0.0233 | 1.515 / 64.00 | plane plate |
| 16 | infinity | 0.8159 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.967 | mm | 0.00387 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip, cemented to the last lens. The image
  lies on the back of the last glass, so the last thickness is glass and not air.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
