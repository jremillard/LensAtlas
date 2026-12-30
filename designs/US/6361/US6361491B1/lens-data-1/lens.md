# Endoscope objective, 9 elements, -1.493 mm

- lens: US6361491B1/lens-data-1
- source: US6361491B1
- example: Lens data (1) in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -1.493
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Optical adaptor for highy
precision endoscope". It has 9 elements with spherical surfaces only. The focal length is -1.493 mm,
with a half field of 30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 11.7 from surface 1.
- Stop: surface 17.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 30 degrees.
- Image plane: the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 1.516 / 64.15 |  |
| 2 | infinity | 0.03 | air |  |
| 3 | infinity | 1.12 | 1.835 / 42.72 | element 1 |
| 4 | -2.297 | 0.54 | air |  |
| 5 | 2.297 | 1.12 | 1.835 / 42.72 | element 2 |
| 6 | infinity | 0.74 | air |  |
| 7 | infinity | 0.03 | air |  |
| 8 | infinity | 3.61 | air |  |
| 9 | 7.721 | 0.8 | 1.883 / 40.76 | element 3 |
| 10 | infinity | 1.84 | air |  |
| 11 | 2.024 | 1.03 | 1.773 / 49.6 | element 4 |
| 12 | -12.96 | 0.3 | 1.593 / 35.31 | element 5 |
| 13 | 1.009 | 1.2 | air |  |
| 14 | 1.686 | 0.88 | 1.773 / 49.6 | element 6 |
| 15 | -4.362 | 0.32 | 1.648 / 33.79 | element 7 |
| 16 | 1.762 | 0.11 | air |  |
| 17 | infinity | 0.03 | air | stop |
| 18 | infinity | 0.5 | 1.516 / 64.14 |  |
| 19 | infinity | 0.09 | air |  |
| 20 | infinity | 1.2 | 1.883 / 40.78 |  |
| 21 | infinity | 0.1 | air |  |
| 22 | 3.625 | 1.1 | 1.847 / 23.78 | element 8 |
| 23 | 1.322 | 1.92 | 1.729 / 54.68 | element 9 |
| 24 | -5.682 | 0.83 | air |  |
| 25 | infinity | 1.6 | 1.514 / 75 |  |
| 26 | infinity | 0.79 | 1.516 / 64.15 |  |
| 27 | infinity | 0.5 | 1.497 / 81.61 |  |
| 28 | infinity | 0.1439353 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface (the sensor) |  | 0 | mm | 0.15 | printed | Lens data (1) in text.md: the table ends at the sensor |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints this table for the objective optical systems 10a and 10b of a stereo adapter:
  the scene is seen from two places.
- The patent prints no focal length. The object distance is printed. The table ends at the image
  sensor; the paraxial image of the object lies 0.144 mm behind its last surface.
- The lens forms an image at the field stop (surface 7) first; the lenses behind it image it once
  more onto the sensor.
- The table was read by an AI from the text of the patent and traced before it was taken.
