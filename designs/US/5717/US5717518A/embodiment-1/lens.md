# Ultraviolet objective with mirrors for wafer inspection, NA 0.9, 0.2 to 0.4 µm

- lens: US5717518A/embodiment-1
- source: US5717518A
- example: Lens data (Embodiment #1), FIG. 1, in text.md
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
- Image: surface 27, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | 1105.7 | 4 | SiO2 | patent surface 1 |
| 2 | sphere | 53.051 | 2.5 | air | patent surface 2 |
| 3 | sphere | 284.061 | 5 | SiO2 | patent surface 3 |
| 4 | sphere | -57.181 | 60 | air | patent surface 4 |
| 5 | sphere | 39.782 | 15 | SiO2 | patent surface 5 |
| 6 | sphere | 13.379 | 7.977 | air | patent surface 6 |
| 7 | sphere | -12.955 | 5.169 | SiO2 | patent surface 7 |
| 8 | sphere | -17.192 | 1 | air | patent surface 8 |
| 9 | sphere | 42.964 | 8 | SiO2 | patent surface 9 |
| 10 | sphere | -55.269 | 1 | air | patent surface 10 |
| 11 | sphere | 18.436 | 8 | SiO2 | patent surface 11 |
| 12 | sphere | 91.574 | 6.253 | air | patent surface 12 |
| 13 | sphere | -20.802 | 4 | SiO2 | patent surface 13 |
| 14 | sphere | -21.768 | 17.12 | air | patent surface 14 |
| 15 | sphere | 7.217 | 5.494 | SiO2 | patent surface 15 |
| 16 | sphere | 2.259 | 3 | CaF2 | patent surface 16 |
| 17 | sphere | -11.76 | 1.5 | SiO2 | patent surface 17 |
| 18 | sphere | 373.721 | 39.73 | air | patent surface 18 |
| 19 | sphere | infinity | 7 | SiO2 | patent surface 19 |
| 20 | sphere | infinity | -7 | mirror | mirror coating on the back of the glass, patent surface 20 |
| 21 | sphere | infinity | -36 | air | patent surface 21 |
| 22 | sphere | 50.47 | -9.5 | SiO2 | patent surface 22 |
| 23 | sphere | 64.29 | 9.5 | mirror | mirror coating on the back of the glass, patent surface 23 |
| 24 | sphere | 50.47 | 36 | air | patent surface 24 |
| 25 | sphere | infinity | 7 | SiO2 | patent surface 25 |
| 26 | sphere | infinity | 1.5 | air | patent surface 26 |
| 27 | sphere | infinity |  |  | image |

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
  axis meets within 0.16 waves at each wavelength, at NA 0.9. So the whole table is right.
- Stop: the text does not name one. A plane at the front, the first surface, is only a choice. The
  light enters parallel, as from a microscope with a tube lens.
- The light goes through the small field lenses, then through a plate with a mirror coating, is
  reflected at the back of a thick curved lens (surface 23), reflected again at the plate, and
  leaves through a hole in the coating. The middle of the light is lost there, and the patent gives
  no size for the hole.
- Field: the patent gives a field of about 0.5 mm diameter on the wafer.
- Focal length: not printed. It follows from the table, 11.67 mm.
- Surface 20 and surface 23 are mirror coatings on glass: the light stays in the fused silica.
- Aperture: the entrance pupil diameter follows from NA 0.9 and the focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
