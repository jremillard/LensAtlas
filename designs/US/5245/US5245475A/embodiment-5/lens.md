# Zoom camera adapter for an endoscope with its eyepiece lenses in front, 12 elements

- lens: US5245475A/embodiment-5
- source: US5245475A
- example: Embodiment 5 in text.md
- type: endoscope objective
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: -9.2811 to 1.9438
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Imaging optical system for
endoscopes". It has 12 elements with spherical surfaces only. The focal length is -9.2811 to 1.9438
mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 0.8261 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d12 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|
| 1 | -9.2811 | 0.8261 | 2.268 | 3.325 | 0.959 | 6.219548 |
| 2 | 1.9438 | 0.8261 | 3.403 | 0.553 | 2.597 | 6.027111 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.8153 | 0.4418 | 1.51823 / 58.96 | element 1 |
| 2 | -1.4579 | 0.1369 | air |  |
| 3 | 2.519 | 0.486 | 1.6223 / 53.2 | element 2 |
| 4 | -2.519 | 0.243 | air |  |
| 5 | -3.1901 | 0.3932 | 1.74 / 28.29 | element 3 |
| 6 | 1.062 | 0.804 | 1.53256 / 45.91 | element 4 |
| 7 | -4.2432 | 1.047 | air |  |
| 8 | -8.2833 | 0.6538 | 1.53256 / 45.91 | element 5 |
| 9 | -2.4748 | 2.0984 | air |  |
| 10 | 6.0567 | 0.6052 | 1.72 / 50.25 | element 6 |
| 11 | -6.0567 | 0.4418 | 1.78472 / 25.71 | element 7 |
| 12 | infinity | d12 | air |  |
| 13 | -3.0094 | 0.6627 | 1.84666 / 23.78 | element 8 |
| 14 | -1.6368 | 0.3534 | 1.62374 / 47.1 | element 9 |
| 15 | 3.8518 | d15 | air |  |
| 16 | 8.3623 | 1.2193 | 1.62041 / 60.06 | element 10 |
| 17 | -5.9383 | 0.0884 | air |  |
| 18 | 4.063 | 2.0808 | 1.51633 / 64.15 | element 11 |
| 19 | -4.063 | 0.3534 | 1.85026 / 32.28 | element 12 |
| 20 | 10.1966 | d20 | air |  |
| 21 | infinity | 0.4418 | 1.51633 / 64.15 | plate |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_rear_1 | focal length of surfaces 10 to 22 | position 1 | 10 | mm | 0.01 | printed | Embodiment 5 in text.md |
| f_rear_2 | focal length of surfaces 10 to 22 | position 2 | 18.905 | mm | 0.01 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first 9 surfaces belong to the endoscope: they show its image, 0.8261 mm in front of them, to
  the zoom adapter from far away. The printed focal lengths, 10 and 18.905 mm, are those of the
  adapter alone (surfaces 10 to 22).
- The patent prints F/8.873 and an image height of 0.39 mm, but not for which part of the system.
- The calculated image moves by 0.19 mm between the two positions. The focal lengths follow to 4
  digits, and the picture would stay in place for a very small change of the object distance of
  about 0.4 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
