# Endoscope objective, 6 elements, 0.5286 mm, f/2.96

- lens: US11543647B2/example-2
- source: US11543647B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5286
- f_number: 2.96
- half_field_deg: 66
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope, endoscope, and image
pickup unit" by OLYMPUS CORPORATION. It has 6 lens elements, one pair of them cemented, and sees 132
degrees at f/2.96. The printed field angle and image height follow from a real chief ray, which
makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at a distance of 15.6 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2372 | 1.88815/40.76 |  |
| 2 | 0.6418 | 0.5346 | air |  |
| 3 | -3.1017 | 0.4 | 1.97189/17.47 |  |
| 4 | -1.816 | 0.2059 | air |  |
| 5 | infinity | 0.44 | 1.49557/75.00 | plane-parallel plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.2007 | air | stop |
| 8 | -11.3385 | 0.6 | 1.88815/40.76 |  |
| 9 | -1.5047 | 0.1042 | air |  |
| 10 | 2.2678 | 0.7012 | 1.69979/55.53 |  |
| 11 | -1.272 | 0.3018 | 1.97189/17.47 |  |
| 12 | -10.0055 | 0.3348 | air |  |
| 13 | 1.6494 | 0.8911 | 1.51825/64.14 |  |
| 14 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 15 | infinity | 0.3898 | 1.50700/63.26 | plane-parallel plate |
| 16 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 66 deg | 0.5 | mm | 0.01 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
