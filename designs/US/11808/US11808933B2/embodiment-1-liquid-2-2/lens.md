# Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 1, liquid with index 1.52

- lens: US11808933B2/embodiment-1-liquid-2-2
- source: US11808933B2
- example: Embodiment 1 with immersion liquid 2-2, Tables 3 and 4, in text.md
- type: microscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18
- numerical_aperture: 0.3
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by KYOCERA SOC Corporation for looking deep into tissue that was made clear
in a liquid, from the patent "Liquid immersion objective, microscope, and observation method". The
specimen lies in the liquid, about 30 mm in front of the lens. A plane glass plate between lens and
liquid is exchanged with the liquid, so that the colors stay corrected.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given as one surface. The light enters as if its pupil lay 50.632071 behind surface 1,
  as printed.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.8.
- Field: image heights up to 1.25.
- Image plane: the specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.674841 | 4 | 1.62004 / 36.26 |  |
| 2 | 487.851219 | 0.2 | air |  |
| 3 | 13.249922 | 5.5 | 1.43875 / 94.66 |  |
| 4 | 10.444724 | 13.702075 | air |  |
| 5 | -21.397265 | 3 | 1.49700 / 81.54 |  |
| 6 | 10.353091 | 14.556918 | air |  |
| 7 | infinity | 6 | 1.43875 / 94.66 |  |
| 8 | -14.652343 | 0.2 | air |  |
| 9 | infinity | 6 | 1.43875 / 94.66 |  |
| 10 | -15.289491 | 2 | 1.51633 / 64.14 |  |
| 11 | 21.774961 | 6 | 1.43875 / 94.66 |  |
| 12 | -38.002712 | 0.2 | air |  |
| 13 | 32.603371 | 6 | 1.43875 / 94.66 |  |
| 14 | -19.590348 | 2 | 1.51633 / 64.14 |  |
| 15 | -1035.779787 | 0.2 | air |  |
| 16 | 35.080215 | 4 | 1.65844 / 50.88 |  |
| 17 | -102.691843 | 0.5 | air |  |
| 18 | infinity | 4.294315 | 1.92286 / 18.9 | exchangeable plate |
| 19 | infinity | 28.925643 | 1.52 / 32.7 | immersion liquid |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.07 | printed | text |
| bf | paraxial focus from the last surface of the table |  | 28.925643 | mm | 0.12 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the pupil lies near the focus on the side of the camera, inside the lens, so that the middle
  rays are nearly parallel to the axis at the specimen. The table prints it as a plane in air.
- The surfaces are in the order of the patent, from the camera side to the specimen.
- The patent gives this lens for three liquids, each with a plate of its own thickness between lens
  and liquid: liquid 1.56 / 30.72764: plate 0.957593, specimen 32.4 behind the plate; liquid 1.52 /
  32.7: plate 4.29432, specimen 28.9256 behind the plate; liquid 1.477 / 39.347657: plate 9.17885,
  specimen 24.3551 behind the plate. All three were traced: the focus follows within 0.02 mm and the
  light on the axis meets within 0.06 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
