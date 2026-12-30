# Zoom lens, 13 elements, 36 to 102 mm, f/3.6 to 4.65

- lens: US5870230A/embodiment-2
- source: US5870230A
- example: Embodiment 2 (table 2) in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 102
- f_number: 3.6 to 4.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 13 elements and 1
aspheric surface. The focal length is 36 to 102 mm at f/3.6 to 4.65. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d14 | d20 | d26 |
|---|---|---|---|---|---|---|
| 1 | 36 | 3.6 | -4.9 | 14.488 | 4.7 | 36.76622 |
| 2 | 66.5 | 4.8 | 5.498 | 6.683 | 2.107 | 47.0283 |
| 3 | 102 | 4.65 | 12.043 | 1.36 | 0.886 | 53.44756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 115.469 | 2.1 | 1.84666 / 23.82 | element 1 |
| 2 | 44.489 | 7.35 | 1.67 / 57.07 | element 2 |
| 3 | -343.699 | 0.1 | air |  |
| 4 | 29.399 | 3.25 | 1.6968 / 56.47 | element 3 |
| 5 | 50.429 | 5.75 | air |  |
| 6 | infinity | d6 | air |  |
| 7 | 67.068 | 1.15 | 1.7725 / 49.77 | element 4 |
| 8 | 14.318 | 3.95 | air |  |
| 9 | -684.36 | 1.1 | 1.67 / 57.07 | element 5 |
| 10 | 36.228 | 0.28 | air |  |
| 11 | 19.738 | 2.6 | 1.84666 / 23.83 | element 6 |
| 12 | 111.064 | 1.62 | air |  |
| 13 | -29.167 | 1.1 | 1.58913 / 61.11 | element 7 |
| 14 | 70.766 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 24.604 | 3.15 | 1.67 / 57.07 | element 8 |
| 17 | -71.587 | 0.15 | air |  |
| 18 | 36.391 | 6 | 1.5168 / 64.2 | element 9 |
| 19 | -15.033 | 2.5 | 1.80741 / 31.59 | element 10 |
| 20 | 91.766 | d20 | air |  |
| 21 | 59.139 | 3 | 1.72 / 42.02 | element 11 |
| 22 | -22.069 | 0.4 | air |  |
| 23 | infinity | 3.21 | air |  |
| 24 | -25.829 | 0.035 | 1.5179 / 52.31 | element 12, asphere |
| 25 | -22.819 | 1.8 | 1.805 / 40.97 | element 13 |
| 26 | 438.4 | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 24 | 0 | -6.5989E-05 | -6.4604E-08 | -6.4909E-09 | 1.1842E-10 | -8.316E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 2 (table 2) in text.md |
| f_2 | focal length | position 2 | 66.5 | mm | 0.266 | printed | Embodiment 2 (table 2) in text.md |
| f_3 | focal length | position 3 | 102 | mm | 0.408 | printed | Embodiment 2 (table 2) in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints -36.391 for the radius of surface 18 and +22.819 for that of surface 25. Both
  signs are wrong. The text says that lens L9 is convex on both sides and that the glass of lens L12
  is concave on both sides. With both signs changed, the three focal lengths follow to 5 digits and
  the light is sharp.
- Surface 6 is the light shielding plate S. It moves with the first group, and the space behind it
  is negative at the shortest focal length.
- The F-number 4.80 at the middle focal length is larger than the 4.65 at the longest one, as
  printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
