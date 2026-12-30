# Zoom telescope of two mirrors that change shape and a doublet, wide end, example L

- lens: US6618209B2/example-l-wide
- source: US6618209B2
- example: example L, in text.md
- type: zoom lens
- elements: 2
- surfaces: sphere, even asphere, mirror
- materials: index and Abbe number
- configurations: 1
- object: infinity
- focal_length_mm: 40
- f_number: 3.08
- half_field_deg: 4.0
- wavelength_um: 0.58756
- reading: AI

## Description

A telescope of the Cassegrain kind for a camera, by Olympus. A concave main mirror and a convex
second mirror change their shapes while the second mirror and a doublet behind it move. Together
this gives a zoom lens of 40 to 60 mm. This file has the lens at the wide end.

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
- Fields, field angle in deg as (x, y): (0, 0), (0, 2.4), (0, -2.4), (3.2, 0), (3.2, 2.4), (3.2,
  -2.4).
- Wavelengths: 0.58756 um. The main one is 0.58756 um.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 17 | air | stop, surface 1 in the patent |
| 2 | even asphere | -56.07 | -13.268 | mirror | mirror that changes its shape, surface 2 in the patent |
| 3 | even asphere | -83.86 | 15 | mirror | mirror that changes its shape, surface 3 in the patent |
| 4 | sphere | 10.17 | 1.8 | 1.5713 / 52.9 | surface 4 in the patent |
| 5 | sphere | -9.11 | 1 | 1.7725 / 49.6 | surface 5 in the patent |
| 6 | sphere | 18.98 | 5 | air | surface 6 in the patent |
| 7 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.66587 | 1.401600E-06 | 5.484100E-09 | -7.204500E-11 | 4.859900E-13 |
| 3 | -24.76 | 1.523300E-05 | 3.390700E-07 | -2.801200E-08 | 8.095700E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| focus | distance from the printed image plane to the place where rays close to the axis meet, mean of x and y | middle of the picture | 0 | mm | 0.02 | printed | image plane of the table of example L in text.md |
| f | focal length, mean of x and y | middle of the picture | 40 | mm | 0.4 | printed | text, description of example L |

## Printed but not compared

- Lateral aberrations: only as curves in figures.

## Notes

- The spots are 1 um rms in the middle, up to 29 um at the middle of the sides of the picture and
  up to 47 um in its corners, for the full pupil. The rays close to the axis meet +0.004 mm from
  the image plane.
- Calculated focal length 40.004 mm in x and 40.004 mm in y, printed 40 mm.
- Entrance pupil diameter: focal length divided by F-number.
- The mirrors change their shapes. A lens file has room for one shape, so every shape that is used
  has a file of its own: example-l-wide, example-l-tele. They are the same lens.
- The numbers were read by a program from the text of the patent and traced before they were
  taken.
