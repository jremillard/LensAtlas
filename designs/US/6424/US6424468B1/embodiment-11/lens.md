# Viewfinder eyepiece for a single-lens reflex camera, 55.8 to 59 mm, 3 lenses

- lens: US6424468B1/embodiment-11
- source: US6424468B1
- example: Embodiment 11, table 11 in text.md
- type: viewfinder
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 55.8 to 59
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
| 1 | 5.4 | 1.6 | 8 |
| 2 | 3.7 | 3.3 | 15 |
| 3 | 0.7 | 6.3 | 15 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 82 | 1.51680 / 64.10 | pentaprism, unfolded |
| 2 | infinity | 0.3 | air |  |
| 3 | 22.25 | 5 | 1.77278 / 49.45 |  |
| 4 | 61 | d4 | air |  |
| 5 | 95 | 1 | 1.72825 / 28.34 |  |
| 6 | 14.821 | d6 | air |  |
| 7 | 17.68 | 12 | 1.71300 / 53.92 |  |
| 8 | 70.73 | d8 | air |  |
| 9 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 59 | mm | 0.29 | printed | table 11 |
| f_2 | focal length | position 2 | 58.4 | mm | 0.29 | printed | table 11 |
| f_3 | focal length | position 3 | 55.8 | mm | 0.28 | printed | table 11 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -3 | 1/m | 0.3 | printed | table 11 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 11 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 2 | 1/m | 0.3 | printed | table 11 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object is the focusing screen. The long block is the pentaprism, unfolded.
- Row 1 of the table is the focal surface and not a row here. Its distance is the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
