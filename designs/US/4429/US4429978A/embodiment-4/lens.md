# Albada viewfinder, 4 elements, with an aspheric face

- lens: US4429978A/embodiment-4
- source: US4429978A
- example: Embodiment 4, in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere, even asphere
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints k in the form 1 + K, so 1 is subtracted here. In the embodiments 8 to 10 the
  picture stays clear away from the axis only that way.

## System

- Object at infinity.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.612 | 1 | 1.491 | asphere |
| 2 | 12.182 | 2.6 | air |  |
| 3 | infinity | 1 | 1.51633 |  |
| 4 | 79.083 | 14.74 | air |  |
| 5 | -150 | 1 | 1.48749 |  |
| 6 | infinity | 0.2 | air |  |
| 7 | 100 | 3.54 | 1.491 |  |
| 8 | -23.847 | 12.1 | air |  |
| 9 | infinity | -1921.105 | air | pupil of the eye, stop |

Materials are refractive indexes. The patent prints no Abbe numbers.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.69E-05 | -8.63E-07 | 5.4E-09 | -1.23E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| vergence | vergence of the light at the eye | far object | -0.5 | dioptre | 0.06 | printed | D of Embodiment 4, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The light of a far object leaves with -0.52 dioptres; the patent prints D = -0.5.
- The half mirror for the frame is one of the faces in the middle. It is not marked in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
