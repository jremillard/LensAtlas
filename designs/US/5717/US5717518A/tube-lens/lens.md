# Ultraviolet microscope tube lens with mirrors, 0.2 to 0.4 µm

- lens: US5717518A/tube-lens
- source: US5717518A
- example: second lens table, FIG. 4, in text.md
- type: microscope tube lens
- elements: 4
- surfaces: sphere, mirror
- materials: fused silica, index calculated
- configurations: 1
- object: infinity
- wavelength_um: 0.245
- reading: AI

## Description

A tube lens for ultraviolet light, by KLA Instruments, from the patent "Broad spectrum ultraviolet
catadioptric imaging system". It belongs to the ultraviolet objective of the same patent (embodiment
1) and makes the picture for the camera. Two thin curved lenses close together and two weak mirrors,
which fold the light, so that the long system stays short. Together with the objective it enlarges
about 100 times.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Materials are given by name. The index is that at 245 nm, see the notes.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 21.006.
- Field: not given in the text.
- Image: surface 7, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -92.965 | 4.989 | SiO2 | patent surface 1 |
| 2 | sphere | -96.42 | 1 | air | patent surface 2 |
| 3 | sphere | 89.44 | 4.616 | SiO2 | patent surface 3 |
| 4 | sphere | 87.394 | 413.186 | air | patent surface 4 |
| 5 | sphere | -1219.4 | -413.186 | mirror | mirror, patent surface 5 |
| 6 | sphere | -1069.7 | 463.186 | mirror | mirror, patent surface 6 |
| 7 | sphere | infinity |  |  | image |

Index at 245 nm: SiO2 (fused silica) 1.51027. A mirror sends the light back.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image from the last surface of the table |  | 463.186 | mm | 1.5 | printed | the last spacing of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent names the glass and prints no index. The index at 245 nm follows from the usual
  dispersion formula (Malitson).
- Image distance: with 21 mm of light, the best focus is at 463.28 mm (printed 463.186). The
  paraxial image is at 462.30 mm.
- Aperture: this is the width of the parallel light that the objective of the same patent takes in
  at NA 0.9.
- The mirrors are tilted in the real system. The patent gives no angles, and the table is drawn
  straight, so the first lens would stand in the light.
- Focal length: not printed. It follows from the table, 1167 mm. The patent also does not print the
  magnification of 100, which is that number divided by the focal length of the objective.
- Field: the text gives 0.5 mm for the objective. Divided by its focal length, that is a half angle
  of 1.2 degrees here.
- The table was read by an AI from the text of the patent and traced before it was taken.
