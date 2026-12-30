# Endoscope objective with an image inside, 13 elements, 1 mm

- lens: US10871641B2/example-5
- source: US10871641B2
- example: Example 5, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 84.6
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with an image inside from the patent "Objective optical system for endoscope
and endoscope" by FUJIFILM Corporation. It has 13 lens elements. The front part makes a first image
and the rear part hands it on to the sensor, so the first lens can be very small: a pinhole look at
a wide scene. All lengths are in units of the focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 8.49 from surface 1.
- Stop: surface 19.
- Aperture: 0.614 mm diameter at the stop.
- Half field: 84.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.25 | 2.00100/29.1 | plane-parallel plate |
| 2 | infinity | 0.05 | air |  |
| 3 | infinity | 0.552 | 1.51680/64.2 |  |
| 4 | -0.515 | 0.085 | air |  |
| 5 | -126.275 | 0.4 | 1.89286/20.4 |  |
| 6 | 1.132 | 1.053 | 1.84666/23.8 |  |
| 7 | -1.511 | 0.362 | air |  |
| 8 | 2.252 | 1.299 | 1.89190/37.1 |  |
| 9 | -10.277 | 0.085 | air |  |
| 10 | 1.011 | 0.551 | 2.00100/29.1 |  |
| 11 | 1.499 | 0.118 | air |  |
| 12 | -9.557 | 0.255 | 1.89286/20.4 |  |
| 13 | 0.511 | 0.365 | air |  |
| 14 | -0.972 | 0.682 | 1.85896/22.7 |  |
| 15 | 0.723 | 0.536 | 1.85150/40.8 |  |
| 16 | -1.317 | 0.085 | air |  |
| 17 | 1.19 | 0.415 | 1.89286/20.4 |  |
| 18 | -5.203 | 0.26 | air |  |
| 19 | infinity | 0.15 | air | stop |
| 20 | -1.014 | 0.789 | 1.89286/20.4 |  |
| 21 | 1.478 | 0.096 | air |  |
| 22 | -2.33 | 0.485 | 1.83481/42.7 |  |
| 23 | -1.402 | 0.085 | air |  |
| 24 | 3.931 | 0.601 | 1.59522/67.7 |  |
| 25 | -0.999 | 0.255 | 1.78472/25.7 |  |
| 26 | -2.235 | 1.622 | air |  |
| 27 | infinity | 2.971 | 1.51633/64.1 | prism and cover of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | data of Example 5 in text.md |
| ih | image height of the chief ray, magnitude | 84.6 deg | 1.165 | mm | 0.0233 | printed | data of Example 5 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the diameter of the stop is not printed. It is calculated so that the light cone at the
  image is the same as in Example 4, which has the same lenses and its stop at the front.
- F-number: condition value (2) gives 6; the light cone at the image has F/6 in the paraxial
  calculation.
- Field: the half field of 84.6 degrees is calculated from the printed condition value (6), HI /
  (tan(ω) |f|) = 0.11, so it is known to about two digits. HI is the largest image height.
- The focal length is negative because the light forms an image inside the lens. The table is scaled
  so that its size is 1.
- Focal length: the table gives -1.001 mm, the patent prints 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
