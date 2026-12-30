# Endoscope objective, 4 elements, 2.19 mm

- lens: US4165917A/embodiment-4
- source: US4165917A
- example: Embodiment 4 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.19
- half_field_deg: 35.05
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Optical Co., Ltd. from the patent "Objective for endoscopes". It
has 4 elements with spherical surfaces only. The focal length is 2.19 mm, with a half field of 35.05
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Half field: 35.05 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.78831 / 47.39 | element 1 |
| 2 | 0.907 | 0.9 | air |  |
| 3 | infinity | 3.59 | 1.78831 / 47.39 |  |
| 4 | infinity | 1.6 | 1.80801 / 40.75 | element 2 |
| 5 | -2.849 | 0.36 | air |  |
| 6 | 15.751 | 1.74 | 1.63854 / 55.42 | element 3 |
| 7 | -1.775 | 0.43 | 1.78472 / 25.76 | element 4 |
| 8 | -11.842 | 7.811665 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.19 | mm | 0.00876 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent calls the focal length used here "fo". The printed Petzval sum Po = -0.295 follows from
  the table too.
- The patent prints 1.3 for the image height. The place of the stop is not printed, so it is not
  compared.
- The table was read by an AI from the text of the patent and traced before it was taken.
