# Zoom telescope of two mirrors that change shape and a doublet, telephoto end, example L

- lens: US6618209B2/example-l-tele
- source: US6618209B2
- example: example L, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 60
- f_number: 4.62
- half_field_deg: 2.7
- wavelength_um: 0.58756
- reading: AI

## Description

A telescope of the Cassegrain kind for a camera, by Olympus. A concave main mirror and a convex
second mirror change their shapes while the second mirror and a doublet behind it move. Together
this gives a zoom lens of 40 to 60 mm. This file has the lens at the telephoto end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right (towards positive
  z).
- Thickness is the distance to the next surface along z. The axes do not turn around at a mirror,
  so between the two mirrors the light runs against z and the thickness is negative.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + A4 r⁴ + A6 r⁶ + A8 r⁸ + A10 r¹⁰ and so on,
  with c = 1/radius.
- Field (x, y): the tangents of the two angles are the slopes of the light in x and y.
- Index and Abbe number are taken as those of the d line (587.56 nm). The patent does not name the
  line.

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 13.
- Fields, field angle in deg as (x, y): (0, 0), (0, 1.6), (0, -1.6), (2.14, 0), (2.14, 1.6),
  (2.14, -1.6).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17 | air | stop, surface 1 in the patent |
| 2 | even asphere | -57.25 | -17 | mirror | mirror that changes its shape, surface 2 in the patent |
| 3 | even asphere | -41.56 | 19.457 | mirror | mirror that changes its shape, surface 3 in the patent |
| 4 | sphere | 10.17 | 1.8 | 1.5713 / 52.9 | surface 4 in the patent |
| 5 | sphere | -9.11 | 1 | 1.7725 / 49.6 | surface 5 in the patent |
| 6 | sphere | 18.98 | 4.275 | air | surface 6 in the patent |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.23246 | 8.446100E-07 | -4.045400E-10 | 5.508100E-12 | 1.684700E-15 |
| 3 | -25.16 | -2.420000E-05 | 1.117300E-06 | -8.106900E-08 | 2.558300E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.02 | printed | image plane of the table of example L in text.md |
| f | focal length, mean of x and y | middle of the picture | 60 | mm | 0.6 | printed | text, description of example L |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 1 um rms in the middle, up to 4 um at the middle of the sides of the picture and
  up to 5 um in its corners, for the full pupil. The rays close to the axis meet -0.010 mm from
  the image plane.
- Calculated focal length 59.977 mm in x and 59.977 mm in y, printed 60 mm.
- Entrance pupil diameter: focal length divided by F-number.
- A misprint in the shape of the second mirror (ASS2, telephoto end) is corrected: A4 is printed
  +2.4200E-5, right is -2.4200E-5. Then the spot in the middle falls from about 200 um to 1 um.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-l-wide, example-l-tele. They are the same lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
