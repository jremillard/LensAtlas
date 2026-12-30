# Endoscope objective, 5 elements, 1.01 mm

- lens: US4493537A/embodiment-12
- source: US4493537A
- example: Embodiment 12 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.01
- half_field_deg: 59
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1.01 mm, with a
half field of 59 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0133.
- Half field: 59 degrees.
- Image plane: the paraxial image of the object. The patent prints S = 0.986 for its distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.261 | 0.45 | 1.58913 / 60.97 | element 1 |
| 2 | 0.834 | 1.28 | air |  |
| 3 | infinity | 0.38 | air | stop |
| 4 | -33.554 | 1.05 | 1.6968 / 55.52 | element 2 |
| 5 | -2.325 | 0.1 | air |  |
| 6 | 10.771 | 1.06 | 1.51728 / 69.56 | element 3 |
| 7 | -2.962 | 0.1 | air |  |
| 8 | 2.907 | 1.85 | 1.618 / 63.38 | element 4 |
| 9 | -1.659 | 0.44 | 1.84666 / 23.9 | element 5 |
| 10 | -22.0281 | 0.9845432 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| img | paraxial image from the last surface |  | 0.986 | mm | 0.004 | printed | Embodiment 12 in text.md |
| ih | image height of the chief ray, magnitude | 59 deg | 0.9 | mm | 0.01 | printed | Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints f = 1.0. The table gives 1.0100, and the printed image distance and image height
  follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
