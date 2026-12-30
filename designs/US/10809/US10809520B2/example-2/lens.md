# Endoscope objective with an image inside, 13 elements, 1 mm

- lens: US10809520B2/example-2
- source: US10809520B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0
- half_field_deg: 77.4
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

- Object at a distance of 8.12 from surface 1.
- Stop: surface 17.
- Aperture: 0.451 mm diameter at the stop.
- Half field: 77.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.528 | 1.90043/37.4 |  |
| 2 | -0.524 | 0.545 | 1.89286/20.4 |  |
| 3 | -0.953 | 0.218 | air |  |
| 4 | 15.047 | 0.608 | 1.77250/49.6 |  |
| 5 | -2.404 | 0.615 | air |  |
| 6 | 3.825 | 0.673 | 1.91082/35.3 |  |
| 7 | -4.485 | 0.081 | air |  |
| 8 | 1.176 | 0.718 | 2.00100/29.1 |  |
| 9 | 1.757 | 0.178 | air |  |
| 10 | -5.833 | 0.244 | 1.89286/20.4 |  |
| 11 | 0.642 | 0.324 | air |  |
| 12 | -1.551 | 0.475 | 1.89286/20.4 |  |
| 13 | 0.829 | 0.722 | 1.90043/37.4 |  |
| 14 | -1.587 | 0.081 | air |  |
| 15 | 1.193 | 0.553 | 1.89286/20.4 |  |
| 16 | -4.597 | 0.184 | air |  |
| 17 | infinity | 0.148 | air | stop |
| 18 | -0.955 | 0.244 | 1.84666/23.8 |  |
| 19 | 1.671 | 0.108 | air |  |
| 20 | -1.689 | 0.534 | 1.85150/40.8 |  |
| 21 | -1.029 | 0.081 | air |  |
| 22 | 4.851 | 0.759 | 1.61800/63.3 |  |
| 23 | -0.891 | 0.244 | 1.89286/20.4 |  |
| 24 | -2.532 | 1.552 | air |  |
| 25 | infinity | 2.558 | 1.55920/53.9 | prism in front of the sensor, plane-parallel plate |
| 26 | infinity | 0.244 | 1.51633/64.1 | cover of the sensor, plane-parallel plate |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | data of Example 2 in text.md |
| ih | image height of the chief ray, magnitude | 77.4 deg | 1.115 | mm | 0.0223 | printed | data of Example 2 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Aperture: the diameter of the stop is not printed. It is calculated so that the light cone at the
  image is the same as in Example 1, which has the same lenses and its stop at the front.
- Field: the half field of 77.4 degrees is calculated from the printed condition value (6), HI /
  (tan(ω) |f|) = 0.25, so it is known to about two digits. HI is the largest image height.
- The focal length is negative because the light forms an image inside the lens. The table is scaled
  so that its size is 1.
- Focal length: the table gives -1.002 mm, the patent prints 1.
- The table was read by an AI from the text of the patent and traced before it was taken.
