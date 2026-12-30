# Immersion microscope objective for many liquids, 18 mm, NA 0.3, embodiment 2, liquid with index 1.54

- lens: US11808933B2/embodiment-2-liquid-2-5
- source: US11808933B2
- example: Embodiment 2 with immersion liquid 2-5, Tables 5 and 6, in text.md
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
- Stop: not given as one surface. The light enters as if its pupil lay 47.494549 behind surface 1,
  as printed.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 10.8.
- Field: image heights up to 1.25.
- Image plane: the specimen at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.761732 | 4 | 1.61340 / 44.27 |  |
| 2 | 152.716104 | 0.2 | air |  |
| 3 | 12.969019 | 5.5 | 1.51633 / 64.14 |  |
| 4 | 10.534908 | 13.702075 | air |  |
| 5 | -17.673147 | 3 | 1.43384 / 95.00 |  |
| 6 | 9.856353 | 14.556918 | air |  |
| 7 | 77.457188 | 6 | 1.43384 / 95.00 |  |
| 8 | -14.99262 | 0.2 | air |  |
| 9 | 106.801765 | 6 | 1.43384 / 95.00 |  |
| 10 | -12.962794 | 2 | 1.51633 / 64.14 |  |
| 11 | 20.533237 | 6 | 1.43384 / 95.00 |  |
| 12 | -44.996166 | 0.2 | air |  |
| 13 | 29.919704 | 6 | 1.43384 / 95.00 |  |
| 14 | -20.225265 | 2 | 1.51633 / 64.14 |  |
| 15 | -104.020825 | 0.2 | air |  |
| 16 | 46.318669 | 4 | 1.72916 / 54.68 |  |
| 17 | -402.597992 | 0.5 | air |  |
| 18 | infinity | 8.738823 | 1.43875 / 94.66 | exchangeable plate |
| 19 | infinity | 20.102235 | 1.54 / 28.44165 | immersion liquid |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18 | mm | 0.07 | printed | text |
| bf | paraxial focus from the last surface of the table |  | 20.102235 | mm | 0.12 | printed | Table 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the pupil lies near the focus on the side of the camera, inside the lens, so that the middle
  rays are nearly parallel to the axis at the specimen. The table prints it as a plane in air.
- The surfaces are in the order of the patent, from the camera side to the specimen.
- The patent gives this lens for three liquids, each with a plate of its own thickness between lens
  and liquid: liquid 1.5 / 34.502541: plate 1, specimen 27.6451 behind the plate; liquid 1.54 /
  28.44165: plate 8.73882, specimen 20.1022 behind the plate; liquid 1.56 / 25.183608: plate
  11.9903, specimen 16.8371 behind the plate. All three were traced: the focus follows within 0.02
  mm and the light on the axis meets within 0.06 waves.
- The table was read by an AI from the text of the patent and traced before it was taken.
