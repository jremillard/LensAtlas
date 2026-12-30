# Endoscope objective, 6 elements, 1.087 mm, f/2.972

- lens: US10809521B2/example-12
- source: US10809521B2
- example: Example 12, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.087
- f_number: 2.972
- half_field_deg: 65.3
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective from the patent "Endoscope objective optical system" by OLYMPUS CORPORATION.
It has 6 lens elements, one pair of them cemented, and sees 130.6 degrees at f/2.972. The printed
field angle and image height follow from a real chief ray, which makes it a good test of strong
distortion.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 61.6 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.45 | 1.888/40.76 |  |
| 2 | 1.214 | 1.03 | air |  |
| 3 | -10.91 | 0.97 | 1.972/17.47 |  |
| 4 | -4.12 | 0.23 | air |  |
| 5 | infinity | 0.89 | 1.496/75.00 | plane-parallel plate |
| 6 | infinity | 0.07 | air | stop |
| 7 | infinity | 0.32 | air |  |
| 8 | -3.21 | 0.9 | 1.888/40.76 |  |
| 9 | -2.085 | 0.15 | air |  |
| 10 | 4.407 | 1.14 | 1.700/55.53 |  |
| 11 | -2.47 | 0.67 | 1.972/17.47 |  |
| 12 | -45.866 | 0.5 | air |  |
| 13 | 2.785 | 2.89 | 1.518/64.14 |  |
| 14 | infinity | 0.02 | 1.515/64.00 | cement layer between plates |
| 15 | infinity | 0.78 | 1.507/63.26 | plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ih | image height of the chief ray, magnitude | 65.3 deg | 1 | mm | 0.02 | printed | data of Example 12 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Object: the patent does not print its distance. The value is the distance that is in focus at the
  printed image plane, calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
