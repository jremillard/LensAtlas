# Endoscope objective, 6 elements, 1.038 mm, f/3.975

- lens: US9568725B2/example-3
- source: US9568725B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.038
- f_number: 3.975
- half_field_deg: 66.5
- wavelength_um: 0.5461
- reading: AI

## Description

An endoscope objective by Olympus from the patent "Endoscope objective optical system". It has 6
elements with spherical surfaces only. The focal length is 1.038 mm at f/3.975, with a half field of
66.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index is at the e line (546.1 nm), Abbe number at the d line.

## System

- Object at a distance of 26.7261 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.4476 | 1.88815 / 40.76 |  |
| 2 | 1.3211 | 0.8682 | air |  |
| 3 | -4.7713 | 0.8238 | 1.93429 / 18.90 |  |
| 4 | -3.3911 | 0.5791 | air |  |
| 5 | infinity | 0.8909 | 1.515 / 75.00 | plane plate |
| 6 | infinity | 0.0668 | air | stop |
| 7 | infinity | 0.372 | air |  |
| 8 | 9.3689 | 1.6091 | 1.88815 / 40.76 |  |
| 9 | -3.5637 | 0.2222 | air |  |
| 10 | 4.0031 | 1.5583 | 1.69979 / 55.53 |  |
| 11 | -1.8967 | 0.5587 | 1.93429 / 18.90 |  |
| 12 | infinity | 0.5663 | air |  |
| 13 | 3.3105 | 1.0022 | 1.51825 / 64.14 |  |
| 14 | infinity | 0.0223 | 1.515 / 64.00 | plane plate |
| 15 | infinity | 0.7795 | 1.507 / 63.26 | plane plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.038 | mm | 0.00415 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last surfaces are the cover glasses of the camera chip, cemented to the last lens. The image
  lies on the back of the last glass, so the last thickness is glass and not air.
- The table prints no index and Abbe number after surface 5, so that the filter in front of the stop
  would be air. Here it has the glass 1.51500 / 75.00 of the same filter in examples 2, 4, 6 and 7.
  With it the printed focal length follows.
- The patent prints an image height of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
