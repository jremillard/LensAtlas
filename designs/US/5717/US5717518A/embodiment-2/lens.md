# Ultraviolet objective with mirrors for wafer inspection, NA 0.9, 0.2 to 0.4 µm

- lens: US5717518A/embodiment-2
- source: US5717518A
- example: Lens data (Embodiment #2), in text.md
- type: inspection lens, mirrors and lenses
- elements: 12
- surfaces: sphere, mirror
- materials: fused silica and calcium fluoride, index calculated
- configurations: 1
- object: infinity
- numerical_aperture: 0.9
- object_field_mm: 0.5
- wavelength_um: 0.245
- reading: AI

## Description

An objective for looking at wafers and other samples with ultraviolet light of many wavelengths at
once, 0.2 to 0.4 µm, by KLA Instruments, from the patent "Broad spectrum ultraviolet catadioptric
imaging system". A group of lenses makes a small picture in between. Tiny lenses at that place
correct the colors. Then two mirror coatings on thick pieces of glass focus the light on the sample
with a very wide cone. All pieces are of fused silica, except for one tiny lens of calcium fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 245 nm, see the notes.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 21.006.
- Field: image heights up to 0.25.
- Image: surface 29, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -67.007 | 4 | SiO2 | patent surface 1 |
| 2 | sphere | 50.308 | 2 | air | patent surface 2 |
| 3 | sphere | 120.297 | 6 | SiO2 | patent surface 3 |
| 4 | sphere | -37.494 | 30.636 | air | patent surface 4 |
| 5 | sphere | 24.138 | 10 | SiO2 | patent surface 5 |
| 6 | sphere | 13.441 | 9.532 | air | patent surface 6 |
| 7 | sphere | -13.518 | 7.546 | SiO2 | patent surface 7 |
| 8 | sphere | -17.997 | 1 | air | patent surface 8 |
| 9 | sphere | 34.465 | 6 | SiO2 | patent surface 9 |
| 10 | sphere | -517.022 | 1 | air | patent surface 10 |
| 11 | sphere | 18.268 | 10 | SiO2 | patent surface 11 |
| 12 | sphere | 965.352 | 4.181 | air | patent surface 12 |
| 13 | sphere | -30.177 | 9.746 | SiO2 | patent surface 13 |
| 14 | sphere | -28.138 | 7.892 | air | patent surface 14 |
| 15 | sphere | -19.346 | 2.5 | SiO2 | patent surface 15 |
| 16 | sphere | -36.53 | 1 | air | patent surface 16 |
| 17 | sphere | 6.687 | 5.026 | SiO2 | patent surface 17 |
| 18 | sphere | 2.044 | 0.017 | air | patent surface 18 |
| 19 | sphere | 2.044 | 2 | CaF2 | patent surface 19 |
| 20 | sphere | -90.635 | 36.108 | air | patent surface 20 |
| 21 | sphere | -908.968 | 7 | SiO2 | patent surface 21 |
| 22 | sphere | -1000 | -7 | mirror | mirror coating on the back of the glass, patent surface 22 |
| 23 | sphere | -908.968 | -36 | air | patent surface 23 |
| 24 | sphere | 48.244 | -9.5 | SiO2 | patent surface 24 |
| 25 | sphere | 63.204 | 9.5 | mirror | mirror coating on the back of the glass, patent surface 25 |
| 26 | sphere | 48.244 | 36 | air | patent surface 26 |
| 27 | sphere | -908.968 | 7 | SiO2 | patent surface 27 |
| 28 | sphere | -1000 | 1.5 | air | patent surface 28 |
| 29 | sphere | infinity |  |  | image |

Index at 245 nm: SiO2 (fused silica) 1.51027, CaF2 (calcium fluoride) 1.46918. A mirror sends the
light back into the material in front of it.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial image from the last surface of the table |  | 1.5 | mm | 0.005 | printed | the last spacing of the table |
| na_image | numerical aperture at the sample | axis | 0.9 |  | 0.009 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glasses and prints no index. The index at 245 nm (1.51027 for fused silica
  and 1.46918 for calcium fluoride) follows from the usual dispersion formulas (Malitson).
- Wavelengths: the patent designed the lens with 0.200, 0.220, 0.245, 0.290 and 0.400 µm, all at
  once. The middle one is used here. Traced at 0.20 to 0.40 µm with these formulas, the light on the
  axis meets within 0.24 waves at each wavelength, at NA 0.9. So the whole table is right.
- Stop: the text does not name one. A plane at the front, the first surface, is only a choice. The
  light enters parallel, as from a microscope with a tube lens.
- The light goes through the small field lenses, then through a plate with a mirror coating, is
  reflected at the back of a thick curved lens (surface 25), reflected again at the plate, and
  leaves through a hole in the coating. The middle of the light is lost there, and the patent gives
  no size for the hole.
- Field: the patent gives a field of about 0.5 mm diameter on the wafer.
- Focal length: not printed. It follows from the table, 11.67 mm.
- Surface 22 and surface 25 are mirror coatings on glass: the light stays in the fused silica.
- Aperture: the entrance pupil diameter follows from NA 0.9 and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
