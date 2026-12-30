# Microscope for two magnifications at once, the high one, 10x, NA 0.4

- lens: US6075646A/high-magnification
- source: US6075646A
- example: The lens data, paragraphs 7 to 82 in text.md
- type: microscope system
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 45.555
- magnification: -10
- wavelength_um: 0.5876
- reading: AI

## Description

One of the two light paths of a microscope by Olympus Optical Co., Ltd. that shows the same place
with two magnifications at the same time. Both paths share one objective (surfaces 1 to 14); a half
mirror behind it sends part of the light to each of two cameras. This is the path with the high
magnification, 10 times, with a numerical aperture of 0.4. A tube lens of three elements forms the
image.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 32.53 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.4.
- Field: image heights up to 4.5.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3091.4265 | 7 | 1.883 / 40.78 | element 1 |
| 2 | -36.2706 | 1.1591 | air |  |
| 3 | 175 | 3.875 | 1.74 / 31.71 | element 2 |
| 4 | 29.4149 | 9.5 | 1.456 / 90.31 | element 3 |
| 5 | -69.206 | 0.75 | air |  |
| 6 | 130 | 9.7 | 1.456 / 90.31 | element 4 |
| 7 | -37.6007 | 3.875 | 1.74 / 31.71 | element 5 |
| 8 | -150 | 0.765 | air |  |
| 9 | 21.9699 | 21.8609 | 1.497 / 81.61 | element 6 |
| 10 | -34.3172 | 4.25 | 1.6445 / 40.82 | element 7 |
| 11 | 14.1316 | 5.8713 | air |  |
| 12 | 20.7081 | 8.85 | 1.80518 / 25.43 | element 8 |
| 13 | -99.8331 | 2.5 | 1.66998 / 39.27 | element 9 |
| 14 | 22.0184 | 186 | air |  |
| 15 | 39.802 | 6.3 | 1.48749 / 70.21 | element 10 |
| 16 | 14122.7431 | 0.5 | air |  |
| 17 | 38.1671 | 8 | 1.497 / 81.61 | element 11 |
| 18 | -2533.7456 | 4 | air |  |
| 19 | -165.5936 | 2.7 | 1.67003 / 47.25 | element 12 |
| 20 | 26.2271 | 152.0121 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification | object at 32.53 mm | -10 |  | 0.04 | printed | paragraph 82 of text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The half mirror stands in the 110 mm (or 186 mm) of air behind the objective. It is left out.
- The patent prints the working distance 32.53 mm, the magnification and the field number 9; the
  magnification follows from the table within 0.1 %. The sign of the magnification is calculated.
- The patent does not say where the stop of this path is.
- The table was read by an AI from the text of the patent and traced before it was taken.
