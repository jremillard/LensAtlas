# Zoom projection lens, 12 elements, focal length 1 to 1.32

- lens: US7773309B2/example-4
- source: US7773309B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.32
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 12 elements with spherical surfaces only. The focal length is 1 to 1.32. The last block of
glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d6 | d12 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|
| 1 | 1 | 0.59719 | 0.44406 | 0.06929 | 0.00578 | -0.01247657 |
| 2 | 1.2 | 0.35991 | 0.32308 | 0.23438 | 0.19894 | -0.01799245 |
| 3 | 1.32 | 0.25599 | 0.25843 | 0.33279 | 0.26912 | -0.0216501 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.47779 | 0.17159 | 1.80642 / 34.7 | element 1 |
| 2 | 15.68766 | 0.13134 | air |  |
| 3 | 2.9076 | 0.06204 | 1.51872 / 64 | element 2 |
| 4 | 0.83095 | 0.30886 | air |  |
| 5 | -1.86676 | 0.0446 | 1.59143 / 60.9 | element 3 |
| 6 | 1.91696 | d6 | air |  |
| 7 | -4.97631 | 0.0543 | 1.70442 / 29.9 | element 4 |
| 8 | 1.60674 | 0.04847 | air |  |
| 9 | 1.82108 | 0.22909 | 1.73234 / 54.5 | element 5 |
| 10 | -1.59524 | 0.00388 | air |  |
| 11 | 1.24073 | 0.117 | 1.80811 / 46.3 | element 6 |
| 12 | 3.85365 | d12 | air |  |
| 13 | infinity | 0.38493 | air | stop |
| 14 | 2.13682 | 0.07151 | 1.48915 / 70 | element 7 |
| 15 | -3.93736 | d15 | air |  |
| 16 | 3.51202 | 0.05818 | 1.48915 / 70 | element 8 |
| 17 | 0.81923 | 0.24018 | air |  |
| 18 | -0.52154 | 0.04166 | 1.76167 / 27.3 | element 9 |
| 19 | 1.91104 | 0.22892 | 1.49846 / 81.2 | element 10 |
| 20 | -0.76424 | 0.0039 | air |  |
| 21 | 6.57558 | 0.21874 | 1.62287 / 60 | element 11 |
| 22 | -1.07109 | d22 | air |  |
| 23 | 2.17006 | 0.1557 | 1.80634 / 29.6 | element 12 |
| 24 | -5.59157 | 0.38825 | air |  |
| 25 | infinity | 0.91734 | 1.51825 / 63.9 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.0048 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 1.32 | mm | 0.00528 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are printed for a focal length of 1. They are kept as printed.
- F-number and field are not given in the text.
- The table was read by an AI from the text of the patent and traced before it was taken.
