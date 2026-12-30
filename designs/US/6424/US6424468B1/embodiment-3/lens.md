# Viewfinder eyepiece for a single-lens reflex camera, 67.2 to 77.6 mm, 2 lenses

- lens: US6424468B1/embodiment-3
- source: US6424468B1
- example: Embodiment 3, table 3 in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 67.2 to 77.6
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

- Object at a distance of 0.25 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d6 | d8 | d10 |
|---|---|---|---|
| 1 | 1 | 8.3 | 20.7 |
| 2 | 2.5 | 6.8 | 20.8 |
| 3 | 4.5 | 4.8 | 20.8 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.49108 / 57.57 |  |
| 2 | infinity | 2.25 | air |  |
| 3 | infinity | 92.797 | 1.51680 / 64.10 | pentaprism, unfolded |
| 4 | infinity | 0.1 | air |  |
| 5 | 27.924 | 1 | 1.80518 / 25.35 |  |
| 6 | 16.875 | d6 | air |  |
| 7 | 18.224 | 3.9 | 1.80411 / 46.55 |  |
| 8 | 57.551 | d8 | air |  |
| 9 | infinity | 1 | 1.52216 / 58.80 |  |
| 10 | infinity | d10 | air |  |
| 11 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 77.6 | mm | 0.39 | printed | table 3 |
| f_2 | focal length | position 2 | 72.8 | mm | 0.36 | printed | table 3 |
| f_3 | focal length | position 3 | 67.2 | mm | 0.34 | printed | table 3 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -2.5 | 1/m | 0.3 | printed | table 3 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 3 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1 | 1/m | 0.3 | printed | table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen. The long block is the pentaprism, unfolded.
- Row 1 of the table is the focal surface and not a row here. Its distance is the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
