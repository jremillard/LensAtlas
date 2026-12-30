# Viewfinder eyepiece for a single-lens reflex camera, 64.7 to 69.4 mm, 3 lenses

- lens: US6424468B1/embodiment-10
- source: US6424468B1
- example: Embodiment 10, table 10 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 64.7 to 69.4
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

- Object at a distance of 3.3 from surface 1.
- Stop: surface 9.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d4 | d6 | d8 |
|---|---|---|---|
| 1 | 7 | 1 | 12.5 |
| 2 | 4 | 4 | 15 |
| 3 | 0.5 | 7.5 | 15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 82 | 1.51680 / 64.10 | pentaprism, unfolded |
| 2 | infinity | 0.3 | air |  |
| 3 | 30 | 10 | 1.51680 / 64.10 |  |
| 4 | 200 | d4 | air |  |
| 5 | 150 | 1 | 1.58300 / 29.90 |  |
| 6 | 20 | d6 | air |  |
| 7 | 17.1 | 4 | 1.51680 / 64.10 |  |
| 8 | 82.65 | d8 | air |  |
| 9 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 69.4 | mm | 0.35 | printed | table 10 |
| f_2 | focal length | position 2 | 67.6 | mm | 0.34 | printed | table 10 |
| f_3 | focal length | position 3 | 64.7 | mm | 0.32 | printed | table 10 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -3 | 1/m | 0.3 | printed | table 10 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 10 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1 | 1/m | 0.3 | printed | table 10 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen. The long block is the pentaprism, unfolded.
- Row 1 of the table is the focal surface and not a row here. Its distance is the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
