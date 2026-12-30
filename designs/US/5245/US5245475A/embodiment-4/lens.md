# Zoom camera adapter for an endoscope with its eyepiece lenses in front, 9 elements

- lens: US5245475A/embodiment-4
- source: US5245475A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 5.0574 to 15.446
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Imaging optical system for
endoscopes". It has 9 elements with spherical surfaces only. The focal length is 5.0574 to 15.446
mm. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 7.0772 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | d6 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|
| 1 | 15.446 | 7.0772 | 2.268 | 3.325 | 0.959 | 6.402769 |
| 2 | 5.0574 | 7.0772 | 3.403 | 0.553 | 2.597 | 6.791949 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3736 | 0.3976 | 1.78472 / 25.71 | element 1 |
| 2 | 3.6115 | 1.1486 | 1.66672 / 48.32 | element 2 |
| 3 | -8.3036 | 3.5165 | air |  |
| 4 | 6.0567 | 0.6052 | 1.72 / 50.25 | element 3 |
| 5 | -6.0567 | 0.4418 | 1.78472 / 25.71 | element 4 |
| 6 | infinity | d6 | air |  |
| 7 | -3.0094 | 0.6627 | 1.84666 / 23.78 | element 5 |
| 8 | -1.6368 | 0.3534 | 1.62374 / 47.1 | element 6 |
| 9 | 3.8518 | d9 | air |  |
| 10 | 8.3623 | 1.2193 | 1.62041 / 60.06 | element 7 |
| 11 | -5.9383 | 0.0884 | air |  |
| 12 | 4.063 | 2.0808 | 1.51633 / 64.15 | element 8 |
| 13 | -4.063 | 0.3534 | 1.85026 / 32.28 | element 9 |
| 14 | 10.1966 | d14 | air |  |
| 15 | infinity | 0.4418 | 1.51633 / 64.15 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_rear_1 | focal length of surfaces 4 to 16 | position 1 | 10 | mm | 0.01 | printed | Embodiment 4 in text.md |
| f_rear_2 | focal length of surfaces 4 to 16 | position 2 | 18.905 | mm | 0.01 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first 3 surfaces belong to the endoscope: they show its image, 7.0772 mm in front of them, to
  the zoom adapter from far away. The printed focal lengths, 10 and 18.905 mm, are those of the
  adapter alone (surfaces 4 to 16).
- The patent prints F/6.444 and an image height of 1.236 mm, but not for which part of the system.
- The calculated image moves by 0.39 mm between the two positions. The focal lengths follow to 4
  digits, and the picture would stay in place for a very small change of the object distance of
  about 1 %.
- The table was read by an AI from the text of the patent and traced before it was taken.
