# Albada viewfinder, 3 elements

- lens: US4429978A/conventional
- source: US4429978A
- example: conventional finder of FIG. 1, in text.md
- type: viewfinder
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 0.5876
- reading: AI

## Description

An older Albada finder, given by Olympus for comparison: a hollow lens in front and a strong lens at
the eye, so that the scene looks smaller. A half mirror on a lens face in the middle shows the eye a
bright frame that is printed near the eyepiece. Only the way of the light from the scene is in the
table here, not the one of the frame.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 7.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1 | 1.491 |  |
| 2 | 14.068 | 2.6 | air |  |
| 3 | infinity | 1 | 1.51633 |  |
| 4 | 73.501 | 14.74 | air |  |
| 5 | -150 | 4.74 | 1.491 |  |
| 6 | -20.022 | 15 | air |  |
| 7 | infinity | -1013.545 | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | vergence of the light at the eye | far object | -1 | dioptre | 0.06 | printed | D of conventional finder of FIG. 1, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light of a far object leaves with -0.99 dioptres; the patent prints D = -1.
- The half mirror for the frame is one of the faces in the middle. It is not marked in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
