# Helmet display optics with day eyepiece, 32.5 degrees

- lens: US4961626A/table-iii
- source: US4961626A
- example: Table III
- type: headset eyepiece
- elements: 8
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

- Object at a distance of 42.36 from surface 1. It is the face of the tube, a hollow sphere with the
  radius 40 whose center is on the side of the lens.
- Stop: surface 19.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 9.5.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 149.88 | 3 | 1.5855/30 | patent surface 130, polycarbonate |
| 2 | sphere | 53.66 | 18.4184 | air | patent surface 131 |
| 3 | sphere | 110.449 | 7 | 1.49176/57.4 | patent surface 132, acrylic |
| 4 | sphere | -57.279 | 21 | air | patent surface 133 |
| 5 | sphere | infinity | 43 | air | patent surface 134, flat folding mirror, unfolded here |
| 6 | sphere | 316.793 | 4 | 1.49176/57.4 | patent surface 135, acrylic |
| 7 | sphere | -316.793 | 69 | air | patent surface 136 |
| 8 | sphere | 163.725 | 7 | 1.49176/57.4 | patent surface 137, acrylic |
| 9 | sphere | -42.692 | 0 | air | patent surface 138 |
| 10 | sphere | -42.692 | 2 | 1.5855/30 | patent surface 139, polycarbonate |
| 11 | sphere | -135.158 | 130 | air | patent surface 140 |
| 12 | sphere | infinity | 76 | air | patent surface 141, flat folding mirror, unfolded here |
| 13 | sphere | -65.596 | 4.2 | 1.49176/57.4 | patent surface 142, acrylic |
| 14 | sphere | -55.139 | 64 | air | patent surface 143 |
| 15 | sphere | infinity | 25.3 | air | patent surface 144, beam splitter, reflects here, unfolded |
| 16 | sphere | -135.158 | -26.5 | mirror | patent surface 145, combiner, half mirror |
| 17 | sphere | infinity | -3 | 1.49176/57.4 | patent surface 144, acrylic, beam splitter |
| 18 | sphere | infinity | -47 | air | patent surface 146 |
| 19 | sphere | infinity | 0 | air | eye, stop |
| 20 | sphere | infinity |  |  | image |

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
