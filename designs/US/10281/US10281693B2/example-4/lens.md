# Relay lens 1:1 for changing the lens of a camera, NA 0.125, image circle 43 mm

- lens: US10281693B2/example-4
- source: US10281693B2
- example: Example 4 (Table 4) in text.md
- type: relay lens
- elements: 14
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
| 1 | infinity | 10 | 1.816 / 46.6 | element 1 |
| 2 | -47.002 | 22.5 | air |  |
| 3 | infinity | 45.7 | air | plane folding mirror, drawn straight |
| 4 | infinity | 22.5 | air | plane folding mirror, drawn straight |
| 5 | 65.464 | 4.05 | 1.6134 / 44.3 | element 2 |
| 6 | 39.623 | 4 | air |  |
| 7 | 66.819 | 10.05 | 1.72916 / 54.6 | element 3 |
| 8 | -160.956 | 0.2 | air |  |
| 9 | 31.604 | 8 | 1.49782 / 82.6 | element 4 |
| 10 | -48.713 | 6 | 1.6134 / 44.3 | element 5 |
| 11 | 25.641 | 3.5 | air |  |
| 12 | infinity | 3.5 | air | stop |
| 13 | -38.229 | 11.2 | 1.6134 / 44.3 | element 6 |
| 14 | 38.229 | 5.5 | 1.8081 / 22.8 | element 7 |
| 15 | 76.42 | 8.9 | 1.59319 / 67.9 | element 8 |
| 16 | -45.153 | 0.2 | air |  |
| 17 | -70.031 | 3.9 | 1.6134 / 44.3 | element 9 |
| 18 | 34.993 | 19.95 | 1.59319 / 67.9 | element 10 |
| 19 | -62.19 | 1.4 | air |  |
| 20 | 58.411 | 19 | 1.603 / 65.4 | element 11 |
| 21 | -68.336 | 6 | 1.6134 / 44.3 | element 12 |
| 22 | -193.973 | 0.5 | air |  |
| 23 | 54.218 | 10.05 | 1.72916 / 54.6 | element 13 |
| 24 | 102.758 | 17.45 | air |  |
| 25 | -53.529 | 3.9 | 1.56384 / 60.7 | element 14 |
| 26 | 26.828 | 45.4 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.005 | printed | Example 4 (Table 4) in text.md |
| image | paraxial image from the last surface | object 3 in front of surface 1 | 45.4 | mm | 0.2 | printed | Example 4 (Table 4) in text.md |
| exp | distance of the exit pupil from the image | ray from the object height 21.6 through the middle of the stop | 75.98 | mm | 0.2 | printed | Example 4 (Table 4) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Beams traced from object heights 0, 10.8, 16 and 21.6 meet within 0.002, 0.004, 0.012, 0.317 (rms)
  at the image. The image of the edge is at 21.05: -2.5 percent distortion.
- The distance from the exit pupil to the image, for the ray from the edge of the field, is printed
  as 75.98 and calculated as 75.83.
- Two plane mirrors between the first and second group fold the light; the table gives positive
  distances throughout, so the lens is drawn straight.
- The table was read by an AI from the text of the patent and traced before it was taken.
