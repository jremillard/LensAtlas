# Microscope objective, 20 elements, 9.1 mm

- lens: US9746658B2/example-1
- source: US9746658B2
- example: Example 1 in text.md
- type: microscope objective
- elements: 20
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope objective by OLYMPUS CORPORATION from the patent "Objective for microscope". It has 20
elements with spherical surfaces only. The focal length is 9.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.15 | 1.521 / 56.02 |  |
| 2 | infinity | 1.942 | air |  |
| 3 | -12.2481 | 10.09 | 1.883 / 40.76 | element 1 |
| 4 | -17.8211 | 4.612 | 1.603 / 65.44 | element 2 |
| 5 | -16.9951 | 0.1 | air |  |
| 6 | -23.7081 | 1.043 | 1.63779 / 42.41 | element 3 |
| 7 | -28.201 | 5.361 | 1.603 / 65.44 | element 4 |
| 8 | -16.352 | 0.1 | air |  |
| 9 | -40.7739 | 0.838 | 1.63779 / 42.41 | element 5 |
| 10 | -55.9945 | 4.018 | 1.49702 / 81.54 | element 6 |
| 11 | -28.6925 | 0.1 | air |  |
| 12 | 35.2415 | 14.308 | 1.43876 / 94.93 | element 7 |
| 13 | -30.8526 | 1.5 | 1.63779 / 42.41 | element 8 |
| 14 | 72.956 | 8.018 | 1.43876 / 94.93 | element 9 |
| 15 | -42.322 | 0.1 | air |  |
| 16 | 50.1825 | 1.3 | 1.63779 / 42.41 | element 10 |
| 17 | 20.2794 | 11.485 | 1.43876 / 94.93 | element 11 |
| 18 | -94.5855 | 0.2 | air |  |
| 19 | 101.8945 | 1 | 1.63779 / 42.41 | element 12 |
| 20 | 33.4896 | 0.1 | air |  |
| 21 | 30.4321 | 7.731 | 1.43876 / 94.93 | element 13 |
| 22 | -50.4634 | 0.624 | air |  |
| 23 | -42.001 | 1 | 1.67305 / 38.15 | element 14 |
| 24 | -1706.2591 | 5.818 | air |  |
| 25 | -23.7887 | 1.891 | 1.48751 / 70.23 | element 15 |
| 26 | -162.4849 | 6.884 | 1.73806 / 32.26 | element 16 |
| 27 | -31.7625 | 4.144 | air |  |
| 28 | 74.7972 | 5.43 | 1.63779 / 42.41 | element 17 |
| 29 | -199.8224 | 25.089 | air |  |
| 30 | 290.9229 | 1 | 1.49702 / 81.54 | element 18 |
| 31 | 34.8878 | 5.025 | air |  |
| 32 | -15.6607 | 1 | 1.49702 / 81.54 | element 19 |
| 33 | -663.5991 | 1 | 1.63779 / 42.41 | element 20 |
| 34 | -53.4597 | -23.5753 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.1 | mm | 0.051 | printed | the lens table of Example 1 |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A program found the lens in the text of the patent with the help of the Zemax file
  `US09746658-1.zmx` from the page [microscopes](https://www.lens-designs.com/microscopes) of
  lens-designs.com by Daniel J. Reiley, downloaded 2026-12-28. See NOTICE.md. All numbers in this
  file are the printed ones. The printed focal length follows from them.
