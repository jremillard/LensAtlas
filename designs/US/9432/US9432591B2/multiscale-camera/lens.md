# Gigapixel camera: ball lens and one small camera, 53 mm

- lens: US9432591B2/multiscale-camera
- source: US9432591B2
- example: Tables 1 and 2, in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 51.43
- f_number: not given
- half_field_deg: 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera by Duke University in two steps. A ball lens makes a picture on a sphere, and about 200
small cameras behind it each take a part of 5.2 degrees and make it smaller by half. This is the
path through one small camera. Two of its lenses move to focus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Half field: 2.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.8 | 35.568 | 1.620040 / 36.366491 | element 1 |
| 2 | 29.232 | 29.232 | 1.516800 / 64.167336 | element 2 |
| 3 | infinity | 29.232 | 1.516800 / 64.167336 | center plane, element 3 |
| 4 | -29.232 | 35.568 | 1.620040 / 36.366491 | element 4 |
| 5 | -64.8 | 47.099 | air |  |
| 6 | infinity | 52 | air | start of the small camera |
| 7 | 89.27349 | 2.5 | 1.647690 / 33.820209 | element 5 |
| 8 | -89.27349 | 2 | air |  |
| 9 | 31.38401 | 4 | 1.647690 / 33.820209 | element 6 |
| 10 | 13.41187 | 3 | 1.677900 / 55.199566 | element 7 |
| 11 | infinity | 16.59874 | air |  |
| 12 | infinity | 0.6 | air | stop |
| 13 | -9.953985 | 3 | 1.647690 / 33.820209 | element 8 |
| 14 | 10.48493 | 3 | 1.572500 / 57.549310 | element 9 |
| 15 | -10.48493 | 17.56672 | air |  |
| 16 | infinity | 1 | 1.516800 / 64.167336 | infrared cutoff filter |
| 17 | infinity | 2.5 | air |  |
| 18 | 16.93924 | 2.5 | 1.603110 / 60.596819 | element 10 |
| 19 | infinity | 2.7 | air |  |
| 20 | 9.409246 | 7 | 1.805180 / 25.359729 | element 11 |
| 21 | 5.303599 | 2.4 | air |  |
| 22 | infinity | 0.4 | 1.516800 / 64.167336 | cover glass |
| 23 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| im | paraxial image distance from the last surface |  | 0.125 | mm | 0.05 | printed | last thickness of Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sign of the calculated focal length is negative, because there is an image inside. The patent
  prints 51.43 mm for the angular magnification at infinity; the table gives 53.01 mm on the axis.
- The patent prints the radius 4.933 of the light at the stop. With the table this is about F/1.6.
- Table 3 has a second small camera. It is not in LensAtlas: surface 21 is printed as Infinity, and
  with it the image is 0.8 mm off.
- Abbe number of N-SF2: printed as 33.82.0209, read as 33.820209.
- The table was read by an AI from the text of the patent and traced before it was taken.
