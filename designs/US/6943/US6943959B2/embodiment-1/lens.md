# Endoscope objective with two magnifications, embodiment 1

- lens: US6943959B2/embodiment-1
- source: US6943959B2
- example: Embodiment 1 in text.md
- type: endoscope objective
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.467
- wavelength_um: 0.5876
- reading: AI

## Description

A endoscope objective by Olympus Corporation from the patent "Objective optical system". It has 10
elements with spherical surfaces only. The focal length is 1 to 1.467 mm. The table gives 2
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 4.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d7 | d14 | d19 |
|---|---|---|---|---|---|
| 1 | 1 | 13.194 | 2.233 | 0.272 | -0.02447666 |
| 2 | 1.467 | 1.721 | 0.359 | 2.147 | -0.02505287 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2868 | 1.883 / 40.76 | element 1 |
| 2 | 0.7535 | 0.5593 | air |  |
| 3 | infinity | 1.9728 | 1.8061 / 40.92 | element 2 |
| 4 | infinity | 0.3944 | air | stop |
| 5 | -1.8851 | 0.1793 | 1.69895 / 30.13 | element 3 |
| 6 | infinity | 0.7171 | 1.51633 / 64.14 | element 4 |
| 7 | -1.3432 | d7 | air |  |
| 8 | 2.5757 | 1.7927 | 1.755 / 52.32 | element 5 |
| 9 | -3.8567 | 0.5737 | air |  |
| 10 | -1.6457 | 0.2868 | 1.69895 / 30.13 | element 6 |
| 11 | -4.7739 | 0.1793 | air |  |
| 12 | 32.9057 | 0.8605 | 1.72916 / 54.68 | element 7 |
| 13 | 9.6042 | 0.0717 | air |  |
| 14 | infinity | d14 | air |  |
| 15 | infinity | 0.4446 | 1.514 / 75 | element 8 |
| 16 | infinity | 1.4342 | air |  |
| 17 | infinity | 0.5737 | 1.51633 / 64.14 | element 9 |
| 18 | infinity | 0.5737 | 1.52 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 1.467 | mm | 0.00587 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1 at the wide position; the patent prints no scale.
  The object distances are those of the table (D0).
- Stop: the text says that the diaphragm stands behind the prism. The patent also prints its
  distance from surface 2 with the prism counted as air, D_A = 1.652. That is the rear face of the
  prism, surface 4 (calculated 1.652).
- The table was read by an AI from the text of the patent and traced before it was taken.
