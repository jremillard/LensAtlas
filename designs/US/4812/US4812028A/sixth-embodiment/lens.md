# Reducing lens with 7 mirrors and equal centers, 2.25 times, study

- lens: US4812028A/sixth-embodiment
- source: US4812028A
- example: Sixth embodiment, Table 3, FIG. 6, in text.md
- type: lithography, mirrors and lenses
- elements: 12
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.44444
- wavelength_um: 0.5876
- reading: AI

## Description

An early design by Nikon for printing fine patterns with 7 mirrors and a few lenses. Most surfaces
have their center of curvature in the object or in the image, so they give no errors on the axis.
The powers are chosen so that the field is flat. The lens is a study with round numbers. The light
makes an image on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as printed. The patent gives no wavelength.

## System

- Object at a distance of 74.5 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 24, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -74.5 | 30.5 | 1.5 |  |
| 2 | sphere | -105 | 167 | air |  |
| 3 | sphere | -272 | -167 | mirror | concave mirror |
| 4 | sphere | -105 | -15 | 1.5 |  |
| 5 | sphere | -90 | 15 | mirror | convex mirror |
| 6 | sphere | -105 | 167 | air |  |
| 7 | sphere | -272 | -167 | mirror | concave mirror |
| 8 | sphere | -105 | -15 | 1.5 |  |
| 9 | sphere | -90 | -180 | air |  |
| 10 | sphere | 90 | -15 | 1.5 |  |
| 11 | sphere | 105 | -93.947 | air |  |
| 12 | sphere | 198.947 | 93.947 | mirror | concave mirror |
| 13 | sphere | 105 | 15 | 1.5 |  |
| 14 | sphere | 90 | -15 | mirror | convex mirror |
| 15 | sphere | 105 | -93.947 | air |  |
| 16 | sphere | 198.947 | 93.947 | mirror | concave mirror |
| 17 | sphere | 105 | 105 | 1.5 |  |
| 18 | sphere | infinity | 40 | air |  |
| 19 | sphere | -40 | 10 | 1.5 |  |
| 20 | sphere | -50 | 100 | air |  |
| 21 | sphere | -150 | -100 | mirror | concave mirror |
| 22 | sphere | -50 | -50 | 1.5 |  |
| 23 | sphere | infinity | 0 | air |  |
| 24 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 0.44444 |  | 0.00178 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no wavelength and only the round index 1.5. It is a study of the third order errors
  and not a finished lens.
- A mirror whose center of curvature is at the object, and a surface with the aplanatic points of a
  sphere, give no spherical aberration. So the light on the axis meets exactly in one point.
- The image lies in the last plane surface of the lens.
- The plane at the image in the middle and the object plane behind it are one gap here.
- The table was read by an AI from the text of the patent and traced before it was taken.
