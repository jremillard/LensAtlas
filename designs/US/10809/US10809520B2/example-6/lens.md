# Endoscope objective with an image inside, 13 elements, 1 mm

- lens: US10809520B2/example-6
- source: US10809520B2
- example: Example 6, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 59.8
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

- Object at a distance of 6.37 from surface 1.
- Stop: surface 3.
- Aperture: 0.122 mm diameter at the stop.
- Half field: 59.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5 | 2.00100/29.1 | plane-parallel plate |
| 2 | infinity | 0.15 | air |  |
| 3 | infinity | 0.373 | 1.95375/32.3 | stop |
| 4 | -0.558 | 0.102 | air |  |
| 5 | -0.384 | 0.284 | 1.80518/25.4 |  |
| 6 | -0.638 | 0.283 | air |  |
| 7 | 6.354 | 0.48 | 1.77250/49.6 |  |
| 8 | -1.359 | 0.835 | air |  |
| 9 | 3.334 | 1.103 | 1.80518/25.4 |  |
| 10 | -3.062 | 0.064 | air |  |
| 11 | 1.083 | 0.395 | 1.80518/25.4 |  |
| 12 | 5.769 | 0.088 | air |  |
| 13 | -2.007 | 0.191 | 1.51633/64.1 |  |
| 14 | 0.533 | 0.187 | air |  |
| 15 | -1.067 | 0.574 | 1.76182/26.5 |  |
| 16 | 0.653 | 0.459 | 1.78800/47.4 |  |
| 17 | -1.221 | 0.064 | air |  |
| 18 | 0.688 | 0.757 | 1.78800/47.4 |  |
| 19 | 1.82 | 0.192 | air |  |
| 20 | -0.396 | 0.191 | 1.80518/25.4 |  |
| 21 | 1.861 | 0.064 | air |  |
| 22 | -2.1 | 0.37 | 1.62041/60.3 |  |
| 23 | -0.778 | 0.064 | air |  |
| 24 | 2.787 | 0.75 | 1.76200/40.1 |  |
| 25 | -0.81 | 0.191 | 1.78800/47.4 |  |
| 26 | -2.108 | 0.533 | air |  |
| 27 | infinity | 1.975 | 1.55920/53.9 | prism and cover of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | data of Example 6 in text.md |
| ih | image height of the chief ray, magnitude | 59.8 deg | 0.8747 | mm | 0.0175 | printed | data of Example 6 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the printed diameter of the light beam on the first lens surface (surface 3), next to
  the stop is taken for the stop.
- Surface 17: the text prints "-1.22.1". Example 4 has the same lens with -1.221 (surface 15); that
  is used.
- Field: the half field of 59.8 degrees is calculated from the printed condition value (6), HI /
  (tan(ω) |f|) = 0.51, so it is known to about two digits. HI is the largest image height.
- The focal length is negative because the light forms an image inside the lens. The table is scaled
  so that its size is 1.
- Focal length: the table gives -0.9991 mm, the patent prints 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
