# Corrector lens for a digital camera with a beam splitter prism, 2 elements, table 1

- lens: US6798586B1/table-1
- source: US6798586B1
- example: Table 1 in text.md
- type: converter lens
- elements: 2
- surfaces: sphere, ideal lens
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 37.831
- wavelength_um: 0.5876
- reading: AI

## Description

A corrector by Foveon, Inc. that sits between a camera lens and a prism with several image sensors.
It removes the errors that the long glass way of the prism adds. The camera lens is a zoom lens,
modeled with three ideal lenses at its middle setting.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: image heights up to 8.5.
- Image plane: the back of the prism.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | ideal lens | infinity | 6.65 | air | focal length 13.3 |
| 2 | ideal lens | infinity | 6.65 | air | focal length -3.325 |
| 3 | ideal lens | infinity | 1 | air | focal length 9.975 |
| 4 | sphere | 42.4845 | 2.5 | 1.45846 / 67.8 | element 1 |
| 5 | sphere | 349.8583 | 7.5 | air |  |
| 6 | sphere | 460.4052 | 1 | 1.5168 / 64.2 | element 2 |
| 7 | sphere | 37.6445 | 2 | air |  |
| 8 | sphere | infinity | 33.4 | 1.5168 / 64.2 | prism |
| 9 | sphere | infinity | 0 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface |  | 0 | mm | 0.15 | printed | Table 1 in text.md, the image is at the last surface |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The plots of the patent are for f/4 and a square picture of 12 mm, with a half diagonal of 8.5 mm.
- The ideal lenses stand for the camera lens. They are part of the table of the patent.
- The paraxial focus of the table lies at the back of the prism, where the patent has the image,
  within 0.078 mm.
- The aperture is not in the table.
- The index of fused silica (1.45846) and of BK7 (1.5168) is taken from the glass data at the d
  line. The patent names the materials only.
- The table was read by an AI from the text of the patent and traced before it was taken.
