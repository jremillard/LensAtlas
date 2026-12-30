# Mask projection lens 1:1, 173 mm, for alignment

- lens: USRE29856E/alignment
- source: USRE29856E
- example: The table of the embodiment, alignment, in column 5 to 6 of the text, in text.md
- type: lithography, lenses
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 173
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

A lens of Canon that copies the mask pattern onto the silicon wafer in natural size. The cemented
lens in the middle can be exchanged: this is the state for alignment, to see the marks of the mask
and the wafer at the same time. The other lenses stay in place, and so do the mask and the wafer.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 173.5473 from surface 1.
- Stop: not given. Use surface 13. No expected value depends on it.
- Numerical aperture at the object 0.139.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -797.301 | 5 | 1.60342 / 38 | element 1 |
| 2 | 146.811 | 5.928 | air |  |
| 3 | 138.701 | 13 | 1.6779 / 55.3 | element 2 |
| 4 | -253.719 | 0.12 | air |  |
| 5 | 295.785 | 9 | 1.6779 / 55.3 | element 3 |
| 6 | -1048.386 | 0.12 | air |  |
| 7 | 106.192 | 18 | 1.6779 / 55.3 | element 4 |
| 8 | 384.833 | 0.12 | air |  |
| 9 | 80.414 | 20.335 | 1.51633 / 64.1 | element 5 |
| 10 | -145.31 | 11.764 | 1.6393 / 44.9 | element 6 |
| 11 | 45.879 | 15.855 | air |  |
| 12 | -337.179 | 2 | 1.6398 / 34.6 | element 7 |
| 13 | 87.582 | 6 | 1.6485 / 53 | element 8 |
| 14 | -87.582 | 2 | 1.6398 / 34.6 | element 9 |
| 15 | 337.179 | 15.855 | air |  |
| 16 | -45.879 | 11.764 | 1.6393 / 44.9 | element 10 |
| 17 | 145.31 | 20.335 | 1.51633 / 64.1 | element 11 |
| 18 | -80.414 | 0.12 | air |  |
| 19 | -384.833 | 18 | 1.6779 / 55.3 | element 12 |
| 20 | -106.192 | 0.12 | air |  |
| 21 | 1048.386 | 9 | 1.6779 / 55.3 | element 13 |
| 22 | -295.785 | 0.12 | air |  |
| 23 | 253.719 | 13 | 1.6779 / 55.3 | element 14 |
| 24 | -138.701 | 5.928 | air |  |
| 25 | -146.811 | 5 | 1.60342 / 38 | element 15 |
| 26 | 797.301 | 173.5473 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 173 | mm | 1 | printed | The table of the embodiment, alignment, in column 5 to 6 of the text, in text.md |
| magnification | magnification | object at 173.5473 mm | -1 |  | 0.004 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent has several gaps in the table. The lens is symmetric, "of the perfect symmetry type",
  so the other half gives the missing numbers: radius 11 is 45.879 and not -45.879, space 4 is 0.12
  ("012"), index 3 is 1.67790, and index 4 is 1.67790 like its twin (1.63980 is printed).
- Radius 13 is printed as "7. 2". It is taken as 87.582, the mirror image of radius 14.
- The object distance is not printed. It is the one for which the magnification is -1.
- Numerical aperture: from the printed effective F-number 3.6 at magnification 1 (1 / (2 x 3.6) =
  0.139 on each side).
- The indices are those of the d line; the printed focal length is said to be for the e line.
- The table was read by an AI from the text of the patent and traced before it was taken.
