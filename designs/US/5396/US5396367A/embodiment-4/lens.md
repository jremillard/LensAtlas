# Zoom lens, 10 elements, 4.35 to 42.336 mm, f/1.856 to 2.529

- lens: US5396367A/embodiment-4
- source: US5396367A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.35 to 42.336
- f_number: 1.856 to 2.529
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens assembly". It has
10 elements and 3 aspheric surfaces. The focal length is 4.35 to 42.336 mm at f/1.856 to 2.529. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.35 | 2000 | 1.856 | 0.8 | 13.26 | 5.126 | 2.01 | 3.550448 |
| 2 | 22.572 | 2000 | 2.233 | 9.655 | 4.405 | 1.24 | 5.895 | 3.52062 |
| 3 | 42.336 | 2000 | 2.529 | 12.17 | 1.89 | 4.226 | 2.91 | 3.536857 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.597 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 16.852 | 4.9 | 1.58913 / 61.2 | element 2 |
| 3 | -65.769 | 0.12 | air |  |
| 4 | 14.11 | 2.7 | 1.60311 / 60.7 | element 3 |
| 5 | 41.278 | d5 | air |  |
| 6 | 41.278 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 5.056 | 1.91 | air |  |
| 8 | -6.093 | 0.8 | 1.66547 / 55.2 | element 5 |
| 9 | 6.093 | 1.79 | 1.79927 / 24.5 | element 6 |
| 10 | 136.868 | d10 | air |  |
| 11 | 7.326 | 2.8 | 1.60602 / 57.4 | element 7, asphere |
| 12 | -17.508 | 0.91 | air | asphere |
| 13 | 44.011 | 0.7 | 1.80518 / 25.5 | element 8 |
| 14 | 10.288 | d14 | air |  |
| 15 | 9.401 | 0.8 | 1.84666 / 23.9 | element 9 |
| 16 | 6 | 2.9 | 1.60602 / 57.4 | element 10 |
| 17 | -20.386 | d17 | air | asphere |
| 18 | infinity | 4 | 1.51633 / 64.1 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -0.531027 | -1.26176E-04 | -5.03169E-06 | 2.8753E-07 | -9.16376E-10 |
| 12 | -9.56058 | 1.1368E-04 | -6.44825E-06 | 4.13744E-07 | -1.72856E-09 |
| 17 | -4.14909 | 2.68819E-04 | 6.51502E-06 | -1.0638E-07 | -4.69431E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.35 | mm | 0.0174 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 22.572 | mm | 0.0903 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 42.336 | mm | 0.169 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: the only table of spaces for this embodiment is headed "Object at 2 meters away".
- The table was read by an AI from the text of the patent and traced before it was taken.
