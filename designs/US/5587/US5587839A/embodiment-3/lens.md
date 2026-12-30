# Endoscope objective, 5 elements, 1 mm

- lens: US5587839A/embodiment-3
- source: US5587839A
- example: Embodiment 3 in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Fuji Photo Optical Co., Ltd. from the patent "Objective lens system for
endoscope". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.016 behind surface 4, the middle of the space.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.254 | 1.8155 / 44.4 | element 1 |
| 2 | 0.566 | 0.134 | air |  |
| 3 | 1.116 | 0.827 | 1.72342 / 38 | element 2 |
| 4 | infinity | 0.032 | air |  |
| 5 | infinity | 0.515 | 1.72 / 50.3 | element 3 |
| 6 | -0.879 | 0.064 | air |  |
| 7 | infinity | 0.541 | 1.72 / 50.3 | element 4 |
| 8 | -0.713 | 0.254 | 1.78472 / 25.7 | element 5 |
| 9 | -2.818 | 0.725 | air |  |
| 10 | infinity | 0.96 | 1.51633 / 64.1 | glass block |
| 11 | infinity | 0.001752113 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f1bf_f2 | focal length of element 1 times the paraxial focus behind surface 9 (without the glass block), divided by the squared focal length |  | 0.94 |  | 0.008 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1. This is not printed; the table gives 0.9992.
- The glass block at the end (surfaces 10 and 11) touches the sensor: the image falls on its last
  face within 0.002 mm.
- Stop: it stands between the second and the third lens element.
- The table was read by an AI from the text of the patent and traced before it was taken.
