# Helmet display optics with night eyepiece, 40 degrees

- lens: US4961626A/table-ii
- source: US4961626A
- example: Table II
- type: headset eyepiece
- elements: 9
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

- Object at a distance of 61.8632 from surface 1. It is the face of the tube, a hollow sphere with
  the radius 40 whose center is on the side of the lens.
- Stop: surface 21.
- Aperture: 8 mm diameter at the stop.
- Field: object heights up to 9.5.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.488 | 3 | 1.61659/36.6 | patent surface 85, glass F4 |
| 2 | 21.77 | 1.7923 | air | patent surface 86 |
| 3 | 33.991 | 6 | 1.45846/67.8 | patent surface 87, quartz glass |
| 4 | -85.875 | 21.9056 | air | patent surface 88 |
| 5 | -201.985 | 5.5 | 1.45846/67.8 | patent surface 89, quartz glass |
| 6 | -24.617 | 5.2092 | air | patent surface 90 |
| 7 | 175 | 4.5 | 1.45846/67.8 | patent surface 91, quartz glass |
| 8 | -54.941 | 1.433 | air | patent surface 92 |
| 9 | -30.044 | 3 | 1.61659/36.6 | patent surface 93, glass F4 |
| 10 | -384.855 | 34.294 | air | patent surface 94 |
| 11 | infinity | 19 | air | patent surface 95, flat folding mirror, unfolded here |
| 12 | -221.803 | 5 | 1.45846/67.8 | patent surface 96, quartz glass |
| 13 | -74.673 | 93 | air | patent surface 97 |
| 14 | 1863.457201 | 7 | 1.49176/57.4 | patent surface 112, acrylic |
| 15 | -39.515 | 21 | air | patent surface 113 |
| 16 | infinity | 20.5 | air | patent surface 114, flat folding mirror, unfolded here |
| 17 | infinity | 4 | 1.49176/57.4 | patent surface 115, acrylic |
| 18 | -83.478 | 0.5 | air | patent surface 116 |
| 19 | 39.515 | 4.5 | 1.49176/57.4 | patent surface 117, acrylic |
| 20 | infinity | 25 | air | patent surface 118 |
| 21 | infinity | 0 | air | eye, stop |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| field_of_view | full field of view | tube picture 19 mm wide | 40.0 | deg | 2 | printed | text |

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
