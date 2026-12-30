# Eyepiece, 2 elements, 57.711 to 59.633 mm

- lens: US4437750A/embodiment-1
- source: US4437750A
- example: Table of the embodiment in text.md
- type: eyepiece
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

The eyepiece of a single-lens reflex camera by Olympus, with a changeable dioptre. Light comes from
the picture on the focusing glass, passes the pentagonal prism (drawn straight) and two lenses.
Three settings of the lenses adapt it to the eye.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 1.17 from surface 1.
- Stop: not given as one surface. It is the pupil of the eye, 105 behind the focusing glass.
- Aperture: 4 mm diameter at the stop.
- Field: not given in the text.
- Image plane: none, the light leaves nearly parallel.

| position | focal length | d2 | d4 |
|---|---|---|---|
| 1 | 57.711 | 1.4 | 2.2 |
| 2 | 58.462 | 1 | 1.4 |
| 3 | 59.633 | 0.4 | 0.2 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 140 | 79.65 | 1.51633 / 64.15 | pentagonal prism, drawn straight |
| 2 | infinity | d2 | air |  |
| 3 | 32.827 | 1.5 | 1.72825 / 28.46 | element 1 |
| 4 | 18.512 | d4 | air |  |
| 5 | 18.827 | 5 | 1.62041 / 60.27 | element 2 |
| 6 | -2466.124 | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 57.711 | mm | 0.231 | printed | Table of the embodiment in text.md |
| f_2 | focal length | position 2 | 58.462 | mm | 0.234 | printed | Table of the embodiment in text.md |
| f_3 | focal length | position 3 | 59.633 | mm | 0.239 | printed | Table of the embodiment in text.md |
| dioptre_1 | convergence of the light behind the last surface | position 1 | 0.462 | 1/m | 0.1 | printed | Table in text.md |
| dioptre_2 | convergence of the light behind the last surface | position 2 | -0.537 | 1/m | 0.1 | printed | Table in text.md |
| dioptre_3 | convergence of the light behind the last surface | position 3 | -2.075 | 1/m | 0.1 | printed | Table in text.md |
| finder_1 | size of the picture in the finder with a camera lens of 50 mm, which is 50 mm divided by the focal length | position 1 | 0.867 |  | 0.004 | printed | Table in text.md |
| finder_2 | size of the picture in the finder with a camera lens of 50 mm, which is 50 mm divided by the focal length | position 2 | 0.855 |  | 0.004 | printed | Table in text.md |
| finder_3 | size of the picture in the finder with a camera lens of 50 mm, which is 50 mm divided by the focal length | position 3 | 0.839 |  | 0.004 | printed | Table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The dioptre is counted as in the patent.
- Surface 1 of the patent is the flat focusing glass. It is the object here.
- The table was read by an AI from the text of the patent and traced before it was taken.
