# Helmet display optics with day eyepiece, 31 degrees

- lens: US4968123A/table-i
- source: US4968123A
- example: Table I
- type: headset eyepiece
- elements: 7
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 15.5
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a pilot's helmet by United Technologies. A small television tube with a hollow glass
face sits at the back of the helmet. A row of relay lenses makes a picture of it in the air, and the
day eyepiece shows that picture to the eye at a great distance. A half mirror and a hollow half
mirror in front of the eye let the pilot see the world behind the picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 62.6 from surface 1. It is the face of the tube, a hollow sphere with the
  radius 40 whose center is on the side of the lens.
- Stop: surface 16.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 9.5.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 28.285 | 3 | 1.61659/36.6 | patent surface 85, glass F4 |
| 2 | sphere | 20.309 | 2.7313 | air | patent surface 86 |
| 3 | sphere | 52.397 | 5.5 | 1.45846/67.8 | patent surface 87, quartz glass |
| 4 | sphere | -81.2 | 22.46296 | air | patent surface 88 |
| 5 | sphere | -201.985 | 5.5 | 1.45846/67.8 | patent surface 89, quartz glass |
| 6 | sphere | -24.617 | 5.34272 | air | patent surface 90 |
| 7 | sphere | -1253 | 4.5 | 1.45846/67.8 | patent surface 91, quartz glass |
| 8 | sphere | -46.488 | 1.14706 | air | patent surface 92 |
| 9 | sphere | -30.5 | 3 | 1.61659/36.6 | patent surface 93, glass F4 |
| 10 | sphere | -98.331 | 34.3 | air | patent surface 94 |
| 11 | sphere | infinity | 144 | air | patent surface 95, flat folding mirror, unfolded here |
| 12 | sphere | infinity | 33.947919 | air | patent surface 100, beam splitter, reflects here, unfolded |
| 13 | sphere | -137.36 | -35.087919 | mirror | patent surface 101, combiner, half mirror |
| 14 | sphere | infinity | -3 | 1.49176/57.4 | patent surface 100, acrylic, beam splitter |
| 15 | sphere | infinity | -51.42 | air | patent surface 102 |
| 16 | sphere | infinity | 0 | air | eye, stop |
| 17 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| field_of_view | full field of view | tube picture 19 mm wide | 31.0 | deg | 1.5 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives each face as hollow (CV) or bulging (CX) and no sign. The signs here follow from
  that.
- The path is straightened out: the flat folding mirrors are planes that do nothing.
- The patent names the materials and prints no index. Catalog values at the d line are taken: F4
  1.61659, quartz glass 1.45846, acrylic 1.49176, polycarbonate 1.5855.
- Traced, the light of the middle of the tube leaves parallel to within half a dioptre, and the 19
  mm wide picture fills the printed angle.
- Misprint: surface 91 with the radius 1253 is printed as bulging (CX). It must be hollow (CV): then
  the light leaves both eyepieces parallel, to 0.2 and 0.6 dioptres. As printed it is 3.3 and 6.7
  dioptres off. No other face does it for both.
- Table III adds a night vision device whose picture comes in through a beam splitter. Its lenses
  are the ones of table II, so it is not a lens of its own here.
- The table was read by an AI from the text of the patent and traced before it was taken.
