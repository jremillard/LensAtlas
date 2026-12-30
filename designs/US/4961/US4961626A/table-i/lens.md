# Helmet display optics with day eyepiece, 32.5 degrees

- lens: US4961626A/table-i
- source: US4961626A
- example: Table I
- type: headset eyepiece
- elements: 9
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 16.25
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

- Object at a distance of 61.8632 from surface 1. It is the face of the tube, a hollow sphere with
  the radius 40 whose center is on the side of the lens.
- Stop: surface 20.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 9.5.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 35.488 | 3 | 1.61659/36.6 | patent surface 85, glass F4 |
| 2 | sphere | 21.77 | 1.7923 | air | patent surface 86 |
| 3 | sphere | 33.991 | 6 | 1.45846/67.8 | patent surface 87, quartz glass |
| 4 | sphere | -85.875 | 21.9056 | air | patent surface 88 |
| 5 | sphere | -201.985 | 5.5 | 1.45846/67.8 | patent surface 89, quartz glass |
| 6 | sphere | -24.617 | 5.2092 | air | patent surface 90 |
| 7 | sphere | 175 | 4.5 | 1.45846/67.8 | patent surface 91, quartz glass |
| 8 | sphere | -54.941 | 1.433 | air | patent surface 92 |
| 9 | sphere | -30.044 | 3 | 1.61659/36.6 | patent surface 93, glass F4 |
| 10 | sphere | -384.855 | 34.294 | air | patent surface 94 |
| 11 | sphere | infinity | 19 | air | patent surface 95, flat folding mirror, unfolded here |
| 12 | sphere | -221.803 | 5 | 1.45846/67.8 | patent surface 96, quartz glass |
| 13 | sphere | -74.673 | 81.3569 | air | patent surface 97 |
| 14 | sphere | 2000 | 5 | 1.49176/57.4 | patent surface 98, acrylic |
| 15 | sphere | 221.803 | 33.6431 | air | patent surface 99 |
| 16 | sphere | infinity | 34.801353 | air | patent surface 100, beam splitter, reflects here, unfolded |
| 17 | sphere | -128.165 | -35.941353 | mirror | patent surface 101, combiner, half mirror |
| 18 | sphere | infinity | -3 | 1.49176/57.4 | patent surface 100, acrylic, beam splitter |
| 19 | sphere | infinity | -51.42 | air | patent surface 102 |
| 20 | sphere | infinity | 0 | air | eye, stop |
| 21 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| field_of_view | full field of view | tube picture 19 mm wide | 32.5 | deg | 2.5 | printed | text |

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
- The text prints 30 to 35 degrees for the day eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
