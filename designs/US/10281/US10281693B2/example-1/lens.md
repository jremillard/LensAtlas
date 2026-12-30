# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm

- lens: US10281693B2/example-1
- source: US10281693B2
- example: Example 1 (Table 1) in text.md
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
| 1 | 800 | 9 | 1.816 / 46.6 | element 1 |
| 2 | -200.0436 | 1 | air |  |
| 3 | 224.3002 | 11 | 1.816 / 46.6 | element 2 |
| 4 | -73.9653 | 66.7 | air |  |
| 5 | -58.3104 | 4 | 1.6134 / 44.3 | element 3 |
| 6 | 55.3768 | 4 | air |  |
| 7 | 367.6259 | 12.1 | 1.72916 / 54.6 | element 4 |
| 8 | -70.6954 | 0.2 | air |  |
| 9 | 75.9884 | 7.7 | 1.603 / 65.4 | element 5 |
| 10 | -241.3472 | 1.2 | air |  |
| 11 | 43.3465 | 14.39 | 1.49782 / 82.6 | element 6 |
| 12 | -45 | 4.7 | 1.74077 / 27.7 | element 7 |
| 13 | -35 | 3 | 1.6134 / 44.3 | element 8 |
| 14 | 29 | 9.47 | air |  |
| 15 | infinity | 7 | air | stop |
| 16 | -47.3614 | 6.6 | 1.6134 / 44.3 | element 9 |
| 17 | 57.3481 | 5.5 | 1.8081 / 22.8 | element 10 |
| 18 | 115.2202 | 9.2 | 1.603 / 65.4 | element 11 |
| 19 | -48.2142 | 0.2 | air |  |
| 20 | -608.5863 | 3 | 1.6134 / 44.3 | element 12 |
| 21 | 35.0378 | 16 | 1.59319 / 67.9 | element 13 |
| 22 | -79.891 | 1.4 | air |  |
| 23 | 48.7887 | 23 | 1.603 / 65.4 | element 14 |
| 24 | -74.7527 | 4 | 1.673 / 38.2 | element 15 |
| 25 | -124.784 | 21.92 | air |  |
| 26 | -34.4119 | 5 | 1.56384 / 60.7 | element 16 |
| 27 | 42.1197 | 44.05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 1 (Table 1) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1 | 44.05 | mm | 0.2 | printed | Example 1 (Table 1) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 74.22 | mm | 0.2 | printed | Example 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.009, 0.010, 0.014, 0.021 (rms)
  at the image. The image of the edge is at 21.43: -0.8 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 74.22 and calculated as 74.14.
- The table was read by an AI from the text of the patent and traced before it was taken.
