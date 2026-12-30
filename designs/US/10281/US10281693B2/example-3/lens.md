# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm

- lens: US10281693B2/example-3
- source: US10281693B2
- example: Example 3 (Table 3) in text.md
- type: relay lens
- elements: 16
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
- Stop: surface 15.
- Numerical aperture at the object 0.125.
- Field: object heights up to 21.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 800 | 5 | 1.738 / 32.3 | element 1 |
| 2 | 158.0586 | 1 | air |  |
| 3 | 116.9771 | 15 | 1.816 / 46.6 | element 2 |
| 4 | -53.0103 | 58.51 | air |  |
| 5 | -39.3958 | 4 | 1.6134 / 44.3 | element 3 |
| 6 | 88.2832 | 4 | air |  |
| 7 | -394.357 | 12.1 | 1.72916 / 54.6 | element 4 |
| 8 | -69.6984 | 0.2 | air |  |
| 9 | 88.828 | 7.7 | 1.603 / 65.4 | element 5 |
| 10 | -164.197 | 0.2 | air |  |
| 11 | 43.2243 | 16.64 | 1.49782 / 82.6 | element 6 |
| 12 | -30.2572 | 4.7 | 1.6727 / 32.2 | element 7 |
| 13 | -23.2532 | 3.5 | 1.6134 / 44.3 | element 8 |
| 14 | 34.2771 | 7.79 | air |  |
| 15 | infinity | 12.2 | air | stop |
| 16 | -73.0899 | 4.5 | 1.6134 / 44.3 | element 9 |
| 17 | 53.8337 | 8.36 | 1.8081 / 22.8 | element 10 |
| 18 | 89.6646 | 13.94 | 1.59319 / 67.9 | element 11 |
| 19 | -52.2802 | 1.4 | air |  |
| 20 | 75.0836 | 20 | 1.59319 / 67.9 | element 12 |
| 21 | -55 | 4 | 1.6134 / 44.3 | element 13 |
| 22 | -186.878 | 1.4 | air |  |
| 23 | 52.0327 | 18 | 1.59319 / 67.9 | element 14 |
| 24 | -50 | 4 | 1.6134 / 44.3 | element 15 |
| 25 | 996.0024 | 15.5 | air |  |
| 26 | -64.8647 | 5 | 1.56384 / 60.7 | element 16 |
| 27 | 27.6331 | 44.8 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 3 (Table 3) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1 | 44.8 | mm | 0.2 | printed | Example 3 (Table 3) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 74.98 | mm | 0.2 | printed | Example 3 (Table 3) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.004, 0.003, 0.007, 0.055 (rms)
  at the image. The image of the edge is at 21.15: -2.1 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 74.98 and calculated as 74.91.
- The table was read by an AI from the text of the patent and traced before it was taken.
