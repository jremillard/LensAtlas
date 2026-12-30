# Endoscope objective, 5 elements, 0.5 mm, f/3.03

- lens: US10884223B2/example-2
- source: US10884223B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.5
- f_number: 3.03
- half_field_deg: 65.9
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 5 lens elements, one pair of them cemented, and sees 131.8 degrees at f/3.03.
The printed field angle and image height follow from a real chief ray, which makes it a good test of
strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at a distance of 44.3 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2094 | 1.88815/40.76 |  |
| 2 | 0.6637 | 0.4128 | air |  |
| 3 | -4.2118 | 0.4806 | 1.97189/17.47 |  |
| 4 | -2.5093 | 0.4327 | air |  |
| 5 | infinity | 0.4188 | 1.49557/75.00 | plane-parallel plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.1421 | air | stop |
| 8 | 6.0661 | 0.6083 | 1.69979/55.53 |  |
| 9 | -1.2925 | 0.2488 | air |  |
| 10 | 1.3596 | 0.8311 | 1.65425/58.55 |  |
| 11 | -1.017 | 0.3243 | 1.97189/17.47 |  |
| 12 | -7.1147 | 0.0792 | air |  |
| 13 | infinity | 0.4711 | 1.51825/64.14 | plane-parallel plate |
| 14 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 15 | infinity | 0.37 | 1.50700/63.26 | plane-parallel plate |
| 16 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 65.9 deg | 0.47 | mm | 0.0094 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
