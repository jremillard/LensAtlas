# Endoscope objective, 4 elements, 0.5 mm

- lens: US4984878A/embodiment-1
- source: US4984878A
- example: Embodiment 1 (Table 1) in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.5
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Ojective lens for
endoscope". It has 4 elements with spherical surfaces only. The focal length is 0.5 mm, with a half
field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.033 behind surface 4, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 45 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.505 | 0.296 | 1.72916 / 54.8 | element 1 |
| 2 | 0.548 | 0.099 | air |  |
| 3 | 0.921 | 0.494 | 1.66755 / 41.9 | element 2 |
| 4 | 11.727 | 0.066 | air |  |
| 5 | -11.727 | 0.657 | 1.72916 / 54.8 | element 3 |
| 6 | -0.714 | 0.281 | air |  |
| 7 | 0.691 | 0.968 | 1.60738 / 56.7 | element 4 |
| 8 | infinity | 0.0001654383 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.5 | mm | 0.002 | printed | Embodiment 1 (Table 1) in text.md |
| bf | paraxial focus from the last surface |  | 0 | mm | 0.004 | printed | Embodiment 1 (Table 1) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent only says that it lies between the second and the third lens.
- Bf = 0: the image lies on the last surface, where the bundle of optical fibers or the image sensor
  is cemented.
- The text of the patent prints 11.72916 for the index of the third lens: 1.72916.
- The table was read by an AI from the text of the patent and traced before it was taken.
