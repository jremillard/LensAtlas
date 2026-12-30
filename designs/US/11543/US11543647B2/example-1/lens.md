# Endoscope objective, 6 elements, 0.5262 mm, f/2.97

- lens: US11543647B2/example-1
- source: US11543647B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5262
- f_number: 2.97
- half_field_deg: 66.3
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope, endoscope, and image
pickup unit" by OLYMPUS CORPORATION. It has 6 lens elements, one pair of them cemented, and sees
132.6 degrees at f/2.97. The printed field angle and image height follow from a real chief ray,
which makes it a good test of strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at a distance of 36.7 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2227 | 1.88815/40.76 |  |
| 2 | 0.6837 | 0.5233 | air |  |
| 3 | -3.1793 | 0.4788 | 1.97189/17.47 |  |
| 4 | -1.8898 | 0.2673 | air |  |
| 5 | infinity | 0.4454 | 1.49557/75.00 | plane-parallel plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.2116 | air | stop |
| 8 | -7.9376 | 0.5902 | 1.88815/40.76 |  |
| 9 | -1.4053 | 0.0891 | air |  |
| 10 | 2.1058 | 0.7016 | 1.69979/55.53 |  |
| 11 | -1.3563 | 0.3007 | 1.97189/17.47 |  |
| 12 | infinity | 0.2906 | air |  |
| 13 | 1.6281 | 0.8352 | 1.51825/64.14 |  |
| 14 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 15 | infinity | 0.3898 | 1.50700/63.26 | plane-parallel plate |
| 16 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 66.3 deg | 0.5 | mm | 0.01 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
