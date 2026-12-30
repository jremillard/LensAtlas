# Endoscope objective with an image inside, 13 elements, 1 mm

- lens: US10871641B2/example-2
- source: US10871641B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 78.3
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

- Object at a distance of 8.11 from surface 1.
- Stop: surface 17.
- Aperture: 0.319 mm diameter at the stop.
- Half field: 78.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.535 | 1.72916/54.7 |  |
| 2 | -0.489 | 0.314 | 1.89286/20.4 |  |
| 3 | -1.137 | 0.081 | air |  |
| 4 | -4.707 | 0.531 | 1.77250/49.6 |  |
| 5 | -1.382 | 0.081 | air |  |
| 6 | 9.424 | 0.519 | 1.89190/37.1 |  |
| 7 | -2.946 | 0.892 | air |  |
| 8 | 1.308 | 0.661 | 2.00100/29.1 |  |
| 9 | 14.334 | 0.121 | air |  |
| 10 | -13.335 | 0.243 | 1.89286/20.4 |  |
| 11 | 0.733 | 1.522 | air |  |
| 12 | 3.746 | 0.243 | 1.78470/26.3 |  |
| 13 | 0.836 | 0.734 | 1.73800/32.3 |  |
| 14 | -2.071 | 0.081 | air |  |
| 15 | 0.738 | 1.05 | 1.48749/70.2 |  |
| 16 | -3.192 | 0 | air |  |
| 17 | infinity | 0.118 | air | stop |
| 18 | -0.537 | 0.243 | 1.84666/23.8 |  |
| 19 | 1.222 | 0.091 | air |  |
| 20 | -1.755 | 0.793 | 1.62041/60.3 |  |
| 21 | -1.134 | 0.081 | air |  |
| 22 | 3.343 | 0.714 | 1.59522/67.7 |  |
| 23 | -1.692 | 0.243 | 1.89286/20.4 |  |
| 24 | -2.31 | 0.336 | air |  |
| 25 | infinity | 2.799 | 1.55920/53.9 | prism and cover of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | data of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 78.3 deg | 1.114 | mm | 0.0223 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the diameter of the stop is not printed. It is calculated so that the light cone at the
  image is the same as in Example 1, which has the same lenses and its stop at the front.
- F-number: condition value (2) gives 7.1; the light cone at the image has F/7.2 in the paraxial
  calculation.
- Field: the half field of 78.3 degrees is calculated from the printed condition value (6), HI /
  (tan(ω) |f|) = 0.23, so it is known to about two digits. HI is the largest image height.
- The focal length is negative because the light forms an image inside the lens. The table is scaled
  so that its size is 1.
- Focal length: the table gives -0.9999 mm, the patent prints 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
