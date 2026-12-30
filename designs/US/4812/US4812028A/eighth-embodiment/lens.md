# Reducing lens with 4 mirrors and equal centers, 3.4 times, study

- lens: US4812028A/eighth-embodiment
- source: US4812028A
- example: Eighth embodiment, Table 4, FIG. 8, in text.md
- type: lithography, mirrors and lenses
- elements: 8
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 3.375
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

- Object at a distance of 40 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image: surface 13, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -40 | 10 | 1.5 |  |
| 2 | sphere | -30 | 149.62 | air |  |
| 3 | sphere | -224.623 | -149.62 | mirror | concave mirror |
| 4 | sphere | -75 | -8.33 | 1.5 |  |
| 5 | sphere | -40 | -180 | air |  |
| 6 | sphere | 80 | -20 | 1.5 |  |
| 7 | sphere | 100 | -400 | air |  |
| 8 | sphere | 500 | 400 | mirror | concave mirror |
| 9 | sphere | 100 | -400 | mirror | convex mirror |
| 10 | sphere | 500 | 295 | mirror | concave mirror |
| 11 | sphere | 205 | 5 | 1.5 |  |
| 12 | sphere | 120 | 300 | air |  |
| 13 | sphere | infinity |  |  | image |

The number in the material column is the index. A mirror sends the light back into the material in
front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification, absolute value |  | 3.375 |  | 0.0135 | printed | text |
| image | paraxial image behind the last surface of the table |  | 300 | mm | 0.1 | printed | last thickness of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table has no wavelength and only the round index 1.5. It is a study of the third order errors
  and not a finished lens.
- A mirror whose center of curvature is at the object, and a surface with the aplanatic points of a
  sphere, give no spherical aberration. So the light on the axis meets exactly in one point.
- The table runs from the wafer to the reticle, against the light. So the magnification is larger
  than 1 here.
- The table was read by an AI from the text of the patent and traced before it was taken.
