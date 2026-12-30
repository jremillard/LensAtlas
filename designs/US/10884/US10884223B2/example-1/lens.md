# Endoscope objective, 5 elements, 0.5 mm, f/2.95

- lens: US10884223B2/example-1
- source: US10884223B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- f_number: 2.95
- half_field_deg: 66.2
- wavelength_um: 0.54607
- reading: AI

## Description

An endoscope objective from the patent "Objective optical system for endoscope" by OLYMPUS
CORPORATION. It has 5 lens elements, one pair of them cemented, and sees 132.4 degrees at f/2.95.
The printed field angle and image height follow from a real chief ray, which makes it a good test of
strong distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line, as printed.

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2115 | 1.88815/40.76 |  |
| 2 | 0.6603 | 0.4242 | air |  |
| 3 | -3.0889 | 0.4871 | 1.97189/17.47 |  |
| 4 | -1.9529 | 0.3281 | air |  |
| 5 | infinity | 0.423 | 1.49557/75.00 | plane-parallel plate |
| 6 | infinity | 0 | air |  |
| 7 | infinity | 0.1872 | air | stop |
| 8 | infinity | 0.6251 | 1.69979/55.53 |  |
| 9 | -1.1895 | 0.2131 | air |  |
| 10 | 1.4519 | 0.8357 | 1.65425/58.55 |  |
| 11 | -1.0589 | 0.3277 | 1.97189/17.47 |  |
| 12 | -4.3264 | 0.1405 | air |  |
| 13 | infinity | 0.4759 | 1.51825/64.14 | plane-parallel plate |
| 14 | infinity | 0.01 | 1.51500/64.00 | cement layer between plates |
| 15 | infinity | 0.37 | 1.50700/63.26 | plane-parallel plate |
| 16 | infinity | 0 | air |  |

Materials are index at the e line / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 66.2 deg | 0.475 | mm | 0.0095 | printed | data of Example 1 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. With the printed spaces the image plane is the
  focus of an object that is far away, so infinity is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
