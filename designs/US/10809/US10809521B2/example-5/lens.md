# Endoscope objective, 6 elements, 1.096 mm, f/3.036

- lens: US10809521B2/example-5
- source: US10809521B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.096
- f_number: 3.036
- half_field_deg: 64.8
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 6 lens elements, one pair of them cemented, and sees 129.6 degrees at f/3.036. The printed
field angle and image height follow from a real chief ray, which makes it a good test of strong
distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 64.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.888/40.76 |  |
| 2 | 1.262 | 1.03 | air |  |
| 3 | -10.178 | 0.89 | 1.972/17.47 |  |
| 4 | -4.5 | 0.41 | air |  |
| 5 | infinity | 0.89 | 1.496/75.00 | plane-parallel plate |
| 6 | infinity | 0.07 | air | stop |
| 7 | infinity | 0.32 | air |  |
| 8 | -4.233 | 0.9 | 1.888/40.76 |  |
| 9 | -2.29 | 0.15 | air |  |
| 10 | 4.248 | 1.07 | 1.700/55.53 |  |
| 11 | -2.7 | 0.67 | 1.972/17.47 |  |
| 12 | -195.236 | 0.5 | air |  |
| 13 | 2.838 | 2.89 | 1.518/64.14 |  |
| 14 | infinity | 0.02 | 1.515/64.00 | cement layer between plates |
| 15 | infinity | 0.78 | 1.507/63.26 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 64.8 deg | 1 | mm | 0.02 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. With the printed spaces the image plane is the
  focus of an object that is far away, so infinity is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
