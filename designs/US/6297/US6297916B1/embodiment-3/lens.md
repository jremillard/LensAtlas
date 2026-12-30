# Interferometer imaging lens, 3 elements, 100 mm

- lens: US6297916B1/embodiment-3
- source: US6297916B1
- example: Embodiment 3 in text.md
- type: interferometer imaging lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- wavelength_um: 0.6328
- reading: AI

## Description

An interferometer imaging lens by Fuji Photo Optical Co., Ltd. from the patent "Imaging lens for
interferometric device". It has 3 elements with spherical surfaces only. The focal length is 100 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index at 632.8 nm; the patent prints the d line index.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -25.334 | 10.751 | 1.79885 / 25.4 | element 1 |
| 2 | -25.681 | 3.574 | air |  |
| 3 | -24.724 | 3.844 | 1.51462 / 64.1 | element 2 |
| 4 | -37.542 | 0.107 | air |  |
| 5 | 218.676 | 3.806 | 1.79885 / 25.4 | element 3 |
| 6 | -124.687 | 121.248 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 3 in text.md |
| bf | paraxial focus from the last surface |  | 121.248 | mm | 0.05 | printed | Embodiment 3 in text.md |
| f_element1 | focal length of element 1 in air |  | 183.97 | mm | 0.05 | printed | Table 6 in text.md |
| f_element2 | focal length of element 2 in air |  | -156.68 | mm | 0.05 | printed | Table 6 in text.md |
| f_element3 | focal length of element 3 in air |  | 99.9 | mm | 0.05 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the indices for the d line (1.80518 and 1.51633), but its focal lengths are for
  the red laser light of the interferometer, 632.8 nm. With the indices of these glasses at 632.8 nm
  (1.79885 and 1.51462, calculated from the glass catalog) all four printed focal lengths and the
  printed image distance of 121.248 mm follow. With the printed indices the focal length is 98.60 mm
  and the image distance 119.60 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
