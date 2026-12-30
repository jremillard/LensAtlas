# Albada viewfinder, 4 elements

- lens: US4429978A/embodiment-1
- source: US4429978A
- example: Embodiment 1, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An Albada finder by Olympus: a hollow lens in front and a strong lens at the eye, so that the scene
looks smaller. A half mirror on a lens face in the middle shows the eye a bright frame that is
printed near the eyepiece. Only the way of the light from the scene is in the table here, not the
one of the frame. The eyepiece is split into two lenses, which makes the edge of the field clearer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.491 |  |
| 2 | 13.758 | 2.6 | air |  |
| 3 | infinity | 1 | 1.51633 |  |
| 4 | 78.542 | 14.74 | air |  |
| 5 | -150.595 | 1 | 1.48749 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 100 | 3.54 | 1.491 |  |
| 8 | -24.355 | 15 | air |  |
| 9 | infinity | -1044.783 | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | vergence of the light at the eye | far object | -1 | dioptre | 0.06 | printed | D of Embodiment 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light of a far object leaves with -0.96 dioptres; the patent prints D = -1.
- The half mirror for the frame is one of the faces in the middle. It is not marked in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
