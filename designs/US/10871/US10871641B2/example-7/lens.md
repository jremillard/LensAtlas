# Endoscope objective with an image inside, 10 elements, 1 mm

- lens: US10871641B2/example-7
- source: US10871641B2
- example: Example 7, in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 62.2
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective with an image inside from the patent "Objective optical system for endoscope
and endoscope" by FUJIFILM Corporation. It has 10 lens elements. The front part makes a first image
and the rear part hands it on to the sensor, so the first lens can be very small: a pinhole look at
a wide scene. All lengths are in units of the focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 7.85 from surface 1.
- Stop: surface 12.
- Aperture: 0.774 mm diameter at the stop.
- Half field: 62.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.416 | 2.00100/29.1 |  |
| 2 | -0.473 | 0.628 | 1.89286/20.4 |  |
| 3 | -1.106 | 0.328 | air |  |
| 4 | 1.541 | 0.559 | 2.00100/29.1 |  |
| 5 | 3.395 | 2.785 | air |  |
| 6 | 1.491 | 0.726 | 1.88300/40.8 |  |
| 7 | -4.662 | 0.079 | air |  |
| 8 | -2.877 | 0.236 | 1.89286/20.4 |  |
| 9 | 5.544 | 0.57 | air |  |
| 10 | 0.937 | 0.616 | 1.89286/20.4 |  |
| 11 | 3.675 | 0.079 | air |  |
| 12 | infinity | 0.063 | air | stop |
| 13 | -0.675 | 0.236 | 1.95906/17.5 |  |
| 14 | 1.705 | 0.079 | air |  |
| 15 | -1.295 | 0.478 | 1.83481/42.7 |  |
| 16 | -0.783 | 0.079 | air |  |
| 17 | 1.588 | 0.631 | 1.72916/54.7 |  |
| 18 | -2.008 | 0.236 | 1.84666/23.8 |  |
| 19 | 5.952 | 0.348 | air |  |
| 20 | infinity | 2.474 | 1.55920/53.9 | prism in front of the sensor, plane-parallel plate |
| 21 | infinity | 0.236 | 1.51633/51.6 | cover of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | data of Example 7 in text.md |
| ih | image height of the chief ray, magnitude | 62.2 deg | 1.079 | mm | 0.0216 | printed | data of Example 7 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the diameter of the stop is not printed. It is calculated so that the light cone at the
  image is the same as in Example 6, which has the same lenses and its stop at the front.
- F-number: condition value (2) gives 8; the light cone at the image has F/2.6 in the paraxial
  calculation.
- Field: the half field of 62.2 degrees is calculated from the printed condition value (6), HI /
  (tan(ω) |f|) = 0.57, so it is known to about two digits. HI is the largest image height.
- The focal length is negative because the light forms an image inside the lens. The table is scaled
  so that its size is 1.
- Radii and spaces are printed with three decimals, so the focal length of 1 is met to 0.4 %.
- Focal length: the table gives -0.9956 mm, the patent prints 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
