# Microscope condenser, 3 elements, 67.352 mm

- lens: US5654832A/lens-1
- source: US5654832A
- example: Lens table 1 of the patent
- type: microscope condenser
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 67.352
- wavelength_um: 0.5876
- reading: program

## Description

A microscope condenser by Olympus Optical Co., Ltd. from the patent "Illumination optical system for
microscopes". It has 3 elements with spherical surfaces only. The focal length is 67.352 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use F/8 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.83 | 8 | 1.6779 / 55.33 | element 1 |
| 2 | 108.255 | 16 | air |  |
| 3 | -22.599 | 2 | 1.64769 / 33.8 | element 2 |
| 4 | -267.886 | 30.7 | air |  |
| 5 | 39.982 | 5.5 | 1.7725 / 49.66 | element 3 |
| 6 | -74.922 | 9.2 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 67.352 | mm | 0.269 | printed | text after the table: focal length f of the condenser lens system 10 |
| bf | paraxial focus from the last surface of the table |  | 9.2 | mm | 0.051 | printed | printed distance to the image |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program. The lens was only taken if the printed focal length follows from
  it, within 0.6 %.
