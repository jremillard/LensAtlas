# Viewfinder eyepiece for a single-lens reflex camera, 59.8 to 61.4 mm, 3 lenses

- lens: US6424468B1/embodiment-7
- source: US6424468B1
- example: Embodiment 7, table 7 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 59.8 to 61.4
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
- Stop: surface 12.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d7 | d9 | d11 |
|---|---|---|---|
| 1 | 2.5 | 9.5 | 18.1 |
| 2 | 4.7 | 7.3 | 20 |
| 3 | 7.4 | 4.6 | 22.5 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.49108 / 57.57 |  |
| 2 | infinity | 2.25 | air |  |
| 3 | infinity | 86.518 | 1.51680 / 64.10 | pentaprism, unfolded |
| 4 | infinity | 0.5 | air |  |
| 5 | 21.136 | 7.1 | 1.71300 / 53.87 |  |
| 6 | 96.945 | 8 | 1.69895 / 30.13 |  |
| 7 | 13.33 | d7 | air |  |
| 8 | 21.554 | 5.2 | 1.77250 / 49.60 |  |
| 9 | 83.401 | d9 | air |  |
| 10 | infinity | 1 | 1.52216 / 58.80 |  |
| 11 | infinity | d11 | air |  |
| 12 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 61.4 | mm | 0.31 | printed | table 7 |
| f_2 | focal length | position 2 | 60.7 | mm | 0.3 | printed | table 7 |
| f_3 | focal length | position 3 | 59.8 | mm | 0.3 | printed | table 7 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -2.7 | 1/m | 0.3 | printed | table 7 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 7 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1 | 1/m | 0.3 | printed | table 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen. The long block is the pentaprism, unfolded.
- Row 1 of the table is the focal surface and not a row here. Its distance is the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
