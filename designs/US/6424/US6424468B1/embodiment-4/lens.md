# Viewfinder eyepiece for a single-lens reflex camera, 61.3 to 62.8 mm, 3 lenses

- lens: US6424468B1/embodiment-4
- source: US6424468B1
- example: Embodiment 4, table 4 in text.md
- type: viewfinder
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 61.3 to 62.8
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 0.25 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4 mm
  for drawings.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | d8 | d10 | d12 |
|---|---|---|---|
| 1 | 2.5 | 9.5 | 17.5 |
| 2 | 5 | 7 | 19.9 |
| 3 | 7.5 | 4.5 | 22.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.2 | 1.49108 / 57.57 |  |
| 2 | infinity | 2.25 | air |  |
| 3 | infinity | 86.518 | 1.51680 / 64.10 | pentaprism, unfolded |
| 4 | infinity | 0.5 | air |  |
| 5 | 22.856 | 6.9 | 1.71300 / 53.93 |  |
| 6 | 800 | 6.5 | air |  |
| 7 | -102.597 | 1.5 | 1.58300 / 29.90 |  |
| 8 | 12.959 | d8 | air | asphere |
| 9 | 21.022 | 3.5 | 1.71300 / 53.93 |  |
| 10 | 120 | d10 | air |  |
| 11 | infinity | 1 | 1.52216 / 58.80 |  |
| 12 | infinity | d12 | air |  |
| 13 | infinity |  | air | pupil of the eye |

Materials are index / Abbe number.

| surface | K | A3 |
|---|---|---|
| 8 | 0 | -6.158E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 62.8 | mm | 0.31 | printed | table 4 |
| f_2 | focal length | position 2 | 62.1 | mm | 0.31 | printed | table 4 |
| f_3 | focal length | position 3 | 61.3 | mm | 0.31 | printed | table 4 |
| dioptre_1 | convergence of the light behind the last surface | position 1, at the pupil of the eye | -3 | 1/m | 0.3 | printed | table 4 |
| dioptre_2 | convergence of the light behind the last surface | position 2, at the pupil of the eye | -1 | 1/m | 0.3 | printed | table 4 |
| dioptre_3 | convergence of the light behind the last surface | position 3, at the pupil of the eye | 1 | 1/m | 0.3 | printed | table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent writes the conic as 1 - K, so its K = 1.0 is a sphere.
- The object is the focusing screen. The long block is the pentaprism, unfolded.
- Row 1 of the table is the focal surface and not a row here. Its distance is the object distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
