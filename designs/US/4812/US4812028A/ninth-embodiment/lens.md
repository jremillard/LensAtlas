# Reducing lens with 4 mirrors and equal centers, 7.6 times, study

- lens: US4812028A/ninth-embodiment
- source: US4812028A
- example: Ninth embodiment, Table 6, FIG. 10, in text.md
- type: lithography, mirrors and lenses
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 7.5938
- wavelength_um: 0.5876
- reading: AI

## Description

An early design by Nikon for printing fine patterns with 4 mirrors and a few lenses. Most surfaces
have their center of curvature in the object or in the image, so they give no errors on the axis.
The powers are chosen so that the field is flat. The lens is a study with round numbers. The light
makes an image on the way.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index as printed. The patent gives no wavelength.

## System

- Object at a distance of 50 from surface 1, in a medium 1.5.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 12, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -30 | 145 | air |  |
| 2 | sphere | -220 | -148.33 | mirror | concave mirror |
| 3 | sphere | -71.667 | -5 | 1.5 |  |
| 4 | sphere | -40 | -100 | air |  |
| 5 | sphere | infinity | -220 | 1.5 |  |
| 6 | sphere | 220 | -270 | air |  |
| 7 | sphere | 490 | 270 | mirror | concave mirror |
| 8 | sphere | 220 | -335.58 | mirror | convex mirror |
| 9 | sphere | 555.58 | 335.58 | mirror | concave mirror |
| 10 | sphere | 220 | 20 | 1.5 |  |
| 11 | sphere | 120 | 300 | air |  |
| 12 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 7.5938 |  | 0.0304 | printed | text |
| image | paraxial image behind the last surface of the table |  | 300 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Correction: the radius of the first mirror is printed as 220.000. It must be -220, concave to the
  object, as in the eighth embodiment. Then magnification and image are as printed.
- The table has no wavelength and only the round index 1.5. It is a study of the third order errors
  and not a finished lens.
- A mirror whose center of curvature is at the object, and a surface with the aplanatic points of a
  sphere, give no spherical aberration. So the light on the axis meets exactly in one point.
- The table runs from the wafer to the reticle, against the light. So the magnification is larger
  than 1 here.
- The object lies on a glass block (index 1.5), 50 behind its first surface. The block is written as
  the medium of the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
