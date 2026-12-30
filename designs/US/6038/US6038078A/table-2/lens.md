# Projection lens, 10 elements, 1 mm, f/2

- lens: US6038078A/table-2
- source: US6038078A
- example: Table 2 in text.md
- type: projection lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fuji Photo Optical Co., Ltd. from the patent "Projection lens". It has 10
elements with spherical surfaces only. The focal length is 1 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.5541 | 0.0304 | 1.5814 / 40.7 | element 1 |
| 2 | 0.3727 | 0.1007 | 1.497 / 81.5 | element 2 |
| 3 | 4.5188 | 0.0017 | air |  |
| 4 | 0.3608 | 0.0762 | 1.7158 / 55.7 | element 3 |
| 5 | 1.1565 | 0.05 | air |  |
| 6 | 1.2073 | 0.0221 | 1.49 / 56.9 | element 4 |
| 7 | 0.2227 | 0.0939 | air |  |
| 8 | 0.3839 | 0.0312 | 1.6396 / 57.1 | element 5 |
| 9 | 0.7376 | 0.0512 | air |  |
| 10 | -6.8188 | 0.0194 | 1.6337 / 34.7 | element 6 |
| 11 | 0.3373 | 0.1684 | air |  |
| 12 | -0.2671 | 0.0249 | 1.6727 / 32.1 | element 7 |
| 13 | 0.5048 | 0.1052 | 1.6204 / 60.3 | element 8 |
| 14 | -0.4646 | 0.0017 | air |  |
| 15 | 1.3871 | 0.0893 | 1.7132 / 39.5 | element 9 |
| 16 | -0.5841 | 0.1302 | air |  |
| 17 | 0.6003 | 0.0487 | 1.7523 / 32.9 | element 10 |
| 18 | 1.3692 | 0.083 | air |  |
| 19 | infinity | 0.3322 | 1.5163 / 64.1 | plate |
| 20 | infinity | 3.87089e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 2 in text.md |
| F2 | focal length of surfaces 6 to 11 |  | -0.31 |  | 0.006 | printed | Table 2 in text.md |
| F3 | focal length of surfaces 12 to 18 |  | 0.52 |  | 0.006 | printed | Table 2 in text.md |
| F2S | focal length of surfaces 8 to 9 |  | 1.21 |  | 0.006 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are given for a focal length of 1.
- F-number: the text says 1.8 to 2.0 for all embodiments.
- The image falls on the last surface of the glass block (within 0.0001).
- Focus on a near screen (magnification 0.012): the spaces 7 and 9 become 0.0832 and 0.0619. With
  them the calculated screen distance is 83.63 in front of surface 1, and the image stays within
  0.0001 of the last surface.
- The table was read by an AI from the text of the patent and traced before it was taken.
