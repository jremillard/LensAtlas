# Endoscope objective, 5 elements, 1 mm

- lens: US4493537A/embodiment-11
- source: US4493537A
- example: Embodiment 11 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- half_field_deg: 58.345
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective lens system for
endoscopes". It has 5 elements with spherical surfaces only. The focal length is 1 mm, with a half
field of 58.345 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 3.
- Numerical aperture at the object 0.0128.
- Half field: 58.345 degrees.
- Image plane: the paraxial image of the object. The patent prints S = 1.05 for its distance.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 80.059 | 0.523 | 1.726 / 53.56 | element 1 |
| 2 | 0.945 | 1.264 | air |  |
| 3 | infinity | 0.376 | air | stop |
| 4 | -30.452 | 1.076 | 1.6968 / 55.52 | element 2 |
| 5 | -2.227 | 0.126 | air |  |
| 6 | 12.588 | 1.139 | 1.51728 / 69.56 | element 3 |
| 7 | -2.878 | 0.126 | air |  |
| 8 | 3.426 | 1.965 | 1.69249 / 58.56 | element 4 |
| 9 | -1.557 | 0.439 | 1.92286 / 21.29 | element 5 |
| 10 | -36.333 | 1.050633 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 11 in text.md |
| img | paraxial image from the last surface |  | 1.05 | mm | 0.004 | printed | Embodiment 11 in text.md |
| ih | image height of the chief ray, magnitude | 58.345 deg | 0.89 | mm | 0.01 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
