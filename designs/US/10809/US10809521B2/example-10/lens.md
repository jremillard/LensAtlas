# Endoscope objective, 6 elements, 1.042 mm, f/2.935

- lens: US10809521B2/example-10
- source: US10809521B2
- example: Example 10, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.042
- f_number: 2.935
- half_field_deg: 66.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 6 lens elements, one pair of them cemented, and sees 133.2 degrees at f/2.935. The printed
field angle and image height follow from a real chief ray, which makes it a good test of strong
distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 91.7 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 66.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.888/40.76 |  |
| 2 | 1.297 | 0.95 | air |  |
| 3 | -4.256 | 0.83 | 1.972/17.47 |  |
| 4 | -3.01 | 0.66 | air |  |
| 5 | infinity | 0.89 | 1.496/75.00 | plane-parallel plate |
| 6 | infinity | 0.07 | air | stop |
| 7 | infinity | 0.31 | air |  |
| 8 | -29.573 | 1.18 | 1.888/40.76 |  |
| 9 | -2.736 | 0.18 | air |  |
| 10 | 4.823 | 1.64 | 1.700/55.53 |  |
| 11 | -3.01 | 0.83 | 1.972/17.47 |  |
| 12 | 38.674 | 0.51 | air |  |
| 13 | 2.8 | 1.33 | 1.518/64.14 |  |
| 14 | infinity | 0.02 | 1.515/64.00 | cement layer between plates |
| 15 | infinity | 0.78 | 1.507/63.26 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 66.6 deg | 1 | mm | 0.02 | printed | data of Example 10 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
