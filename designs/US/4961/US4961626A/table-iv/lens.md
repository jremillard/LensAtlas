# Helmet display optics with night eyepiece, 40 degrees

- lens: US4961626A/table-iv
- source: US4961626A
- example: Table IV
- type: headset eyepiece
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- half_field_deg: 20.0
- wavelength_um: 0.5876
- reading: AI

## Description

The optics of a pilot's helmet by United Technologies. A small television tube with a hollow glass
face sits at the back of the helmet. A row of relay lenses makes a picture of it in the air, and the
night eyepiece shows that picture to the eye at a great distance. The night eyepiece has only lenses
and a full mirror, for more light and a wider picture.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 42.36 from surface 1. It is the face of the tube, a hollow sphere with the
  radius 40 whose center is on the side of the lens.
- Stop: surface 18.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 9.5.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 149.88 | 3 | 1.5855/30 | patent surface 130, polycarbonate |
| 2 | 53.66 | 18.4184 | air | patent surface 131 |
| 3 | 110.449 | 7 | 1.49176/57.4 | patent surface 132, acrylic |
| 4 | -57.279 | 21 | air | patent surface 133 |
| 5 | infinity | 43 | air | patent surface 134, flat folding mirror, unfolded here |
| 6 | 316.793 | 4 | 1.49176/57.4 | patent surface 135, acrylic |
| 7 | -316.793 | 69 | air | patent surface 136 |
| 8 | 163.725 | 7 | 1.49176/57.4 | patent surface 137, acrylic |
| 9 | -42.692 | 0 | air | patent surface 138 |
| 10 | -42.692 | 2 | 1.5855/30 | patent surface 139, polycarbonate |
| 11 | -135.158 | 130 | air | patent surface 140 |
| 12 | infinity | 114 | air | patent surface 141, flat folding mirror, unfolded here |
| 13 | 84.312 | 8 | 1.5855/30 | patent surface 173, polycarbonate |
| 14 | -84.312 | 23 | air | patent surface 174 |
| 15 | infinity | 21 | air | patent surface 175 |
| 16 | 34.836 | 5 | 1.49176/57.4 | patent surface 176, acrylic |
| 17 | infinity | 24 | air | patent surface 177 |
| 18 | infinity | 0 | air | eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| field_of_view | full field of view | tube picture 19 mm wide | 40.0 | deg | 4 | printed | text |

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
- The text prints "approximately 40 degree" for the night eyepiece.
- The table was read by an AI from the text of the patent and traced before it was taken.
