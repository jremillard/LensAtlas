# Endoscope objective, 9 elements, -4.0874 mm

- lens: US6361491B1/lens-data-4
- source: US6361491B1
- example: Lens data (4) in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -4.0874
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical adaptor for highy
precision endoscope". It has 9 elements with spherical surfaces only. The focal length is -4.0874
mm, with a half field of 10 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 29.9 from surface 1.
- Stop: surface 19.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 10 degrees.
- Image plane: the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.883 / 40.76 |  |
| 2 | infinity | 0.2 | air |  |
| 3 | infinity | 2.6 | 1.883 / 40.76 |  |
| 4 | infinity | 2.52 | air |  |
| 5 | infinity | 1.25 | 1.729 / 54.68 | element 1 |
| 6 | -5.202 | 2.8 | air |  |
| 7 | 5.202 | 1.25 | 1.729 / 54.68 | element 2 |
| 8 | infinity | 2.54 | air |  |
| 9 | infinity | 0.03 | air |  |
| 10 | infinity | 3.61 | air |  |
| 11 | 7.721 | 0.8 | 1.883 / 40.76 | element 3 |
| 12 | infinity | 1.84 | air |  |
| 13 | 2.024 | 1.03 | 1.773 / 49.6 | element 4 |
| 14 | -12.96 | 0.3 | 1.593 / 35.31 | element 5 |
| 15 | 1.009 | 1.2 | air |  |
| 16 | 1.686 | 0.88 | 1.773 / 49.6 | element 6 |
| 17 | -4.362 | 0.32 | 1.648 / 33.79 | element 7 |
| 18 | 1.762 | 0.11 | air |  |
| 19 | infinity | 0.03 | air | stop |
| 20 | infinity | 0.4 | 1.516 / 64.14 |  |
| 21 | infinity | 0.09 | air |  |
| 22 | infinity | 1.2 | 1.883 / 40.78 |  |
| 23 | infinity | 0.1 | air |  |
| 24 | 3.567 | 1 | 1.847 / 23.78 | element 8 |
| 25 | 1.273 | 2.02 | 1.729 / 54.68 | element 9 |
| 26 | -5.682 | 0.83 | air |  |
| 27 | infinity | 1.6 | 1.514 / 75 |  |
| 28 | infinity | 0.79 | 1.516 / 64.15 |  |
| 29 | infinity | 0.5 | 1.497 / 81.61 |  |
| 30 | infinity | 0.1151653 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface (the sensor) |  | 0 | mm | 0.15 | printed | Lens data (4) in text.md: the table ends at the sensor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this table for the objective optical system 90 of a stereo adapter: the scene is
  seen from two places.
- The patent prints no focal length. The object distance is printed. The table ends at the image
  sensor; the paraxial image of the object lies 0.115 mm behind its last surface.
- The lens forms an image at the field stop (surface 9) first; the lenses behind it image it once
  more onto the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
