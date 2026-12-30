# Optical disc lens or collimator, 4 elements, 1 mm

- lens: US4206977A/embodiment-3
- source: US4206977A
- example: Embodiment 3 in text.md
- type: optical disc lens or collimator
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An optical disc lens or collimator by Olympus Optical Co., Ltd. from the patent "Reproducing
objective for video disks". It has 4 elements with spherical surfaces only. The focal length is 1
mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 0.9. The patent prints the
  numerical aperture, 0.45, and no F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8521 | 0.3111 | 1.77861 / 25.7 | element 1 |
| 2 | -2.5399 | 0.2348 | air |  |
| 3 | -1.0728 | 0.1001 | 1.51462 / 64.1 | element 2 |
| 4 | -2.7654 | 0.5352 | air |  |
| 5 | 1.3446 | 0.2265 | 1.77861 / 25.7 | element 3 |
| 6 | 3.618 | 0.1847 | air |  |
| 7 | 0.7797 | 0.1788 | 1.77861 / 25.7 | element 4 |
| 8 | infinity | 0.335561 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.02 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the magnification of 1/20, the distance l1 = 0.298 to the protective layer of
  the disk and its thickness t = 0.1311, but not the index of the layer. With 1.51 the table agrees
  within 0.0004: the image of a light source at a magnification of 1/20 lies at the back of the
  layer, and the spherical aberration at the aperture 0.45 is zero there.
- The patent prints f = 1.0; the table gives 0.986. The place of the image and the sharpness agree,
  so the printed number is probably rounded.
- The table was read by an AI from the text of the patent and traced before it was taken.
