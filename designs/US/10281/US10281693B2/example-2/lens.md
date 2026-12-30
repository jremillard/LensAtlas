# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm

- lens: US10281693B2/example-2
- source: US10281693B2
- example: Example 2 (Table 2) in text.md
- type: relay lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- numerical_aperture: 0.125
- wavelength_um: 0.5876
- reading: AI

## Description

Relay lens that images the picture made by one lens once more, upright and in the same size, onto
the sensor of a camera (24 x 36 mm). By NIKON CORPORATION, from the patent "Inverted
equal-magnification relay lens and camera system". It lets a camera use lenses that were made for
another camera or adds room for filters. The ray bundles are as inclined on the sensor as they were
in the first picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3 from surface 1.
- Stop: surface 12.
- Numerical aperture at the object 0.125.
- Field: object heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 9 | 1.816 / 46.6 | element 1 |
| 2 | -51.5089 | 1 | air |  |
| 3 | 105 | 5 | 1.816 / 46.6 | element 2 |
| 4 | 173.0571 | 80.44 | air |  |
| 5 | 70.8043 | 3 | 1.6134 / 44.3 | element 3 |
| 6 | 37.3171 | 5 | air |  |
| 7 | 79.3434 | 10 | 1.72916 / 54.6 | element 4 |
| 8 | -217.8876 | 0.2 | air |  |
| 9 | 37.6569 | 10.55 | 1.49782 / 82.6 | element 5 |
| 10 | -35.6797 | 7.7 | 1.6134 / 44.3 | element 6 |
| 11 | 31.6997 | 3.4 | air |  |
| 12 | infinity | 5.5 | air | stop |
| 13 | -31.7526 | 6.6 | 1.6134 / 44.3 | element 7 |
| 14 | 54.7717 | 5.5 | 1.8081 / 22.8 | element 8 |
| 15 | 151.5919 | 10.36 | 1.603 / 65.4 | element 9 |
| 16 | -42.6892 | 0.2 | air |  |
| 17 | -255.386 | 4 | 1.6134 / 44.3 | element 10 |
| 18 | 46.7755 | 17 | 1.59319 / 67.9 | element 11 |
| 19 | -76.3925 | 1.4 | air |  |
| 20 | 60 | 19 | 1.59319 / 67.9 | element 12 |
| 21 | -47.098 | 6 | 1.6134 / 44.3 | element 13 |
| 22 | -205.7179 | 0.5 | air |  |
| 23 | 94.098 | 10 | 1.72916 / 54.6 | element 14 |
| 24 | 439.4193 | 23.15 | air |  |
| 25 | -40.1367 | 5 | 1.56384 / 60.7 | element 15 |
| 26 | 33.1433 | 44 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 2 (Table 2) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1 | 44 | mm | 0.2 | printed | Example 2 (Table 2) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 74.15 | mm | 0.2 | printed | Example 2 (Table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.005, 0.008, 0.013, 0.025 (rms)
  at the image. The image of the edge is at 21.22: -1.8 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 74.15 and calculated as 74.00.
- The table was read by an AI from the text of the patent and traced before it was taken.
