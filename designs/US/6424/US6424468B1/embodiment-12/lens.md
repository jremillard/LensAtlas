# Viewfinder eyepiece for a single-lens reflex camera, 75.5 to 83.5 mm, 4 lenses

- lens: US6424468B1/embodiment-12
- source: US6424468B1
- example: Embodiment 12, table 12 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 75.5 to 83.5
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera, by Nikon. The user sees the focusing screen through the
prism and this lens. One lens group moves to fit the eye of the user. From the patent "Eyepiece
lens".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1e-06 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d8 | d10 | d12 |
|---|---|---|---|
| 1 | 6.6 | 0.4 | 15 |
| 2 | 3.4 | 3.6 | 18 |
| 3 | 0.9 | 6.1 | 18 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 2 | 1.49108 / 57.57 |  |
| 2 | infinity | 0.5 | air |  |
| 3 | infinity | 4.7 | 1.56882 / 56.04 |  |
| 4 | -65 | 1.8 | air |  |
| 5 | infinity | 96.4 | 1.51680 / 64.10 | pentaprism, unfolded |
| 6 | infinity | 0.1 | air |  |
| 7 | 44 | 11 | 1.71300 / 53.92 |  |
| 8 | 138.6 | d8 | air |  |
| 9 | 128.7 | 2 | 1.72825 / 28.34 |  |
| 10 | 24.538 | d10 | air |  |
| 11 | 24.27 | 11 | 1.71300 / 53.92 |  |
| 12 | 121.372 | d12 | air |  |
| 13 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_rear | focal length of the lens without the field lens | position 1 | 83.5 | mm | 0.4 | printed | table 12 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -3 | 1/m | 0.3 | printed | table 12 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 12 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 0.5 | 1/m | 0.3 | printed | table 12 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen. The long block is the pentaprism, unfolded.
- The printed focal lengths fe (83.5, 79.1 and 75.5 mm) are those of the lens without the field lens
  at the screen. From the table they are 83.57, 79.20 and 75.53 mm.
- The table begins with a glass plate whose first side is the focal surface. The object lies on it.
- The table was read by an AI from the text of the patent and traced before it was taken.
